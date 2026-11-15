#include <dolphin.h>
#include <stdlib.h>
#include <placeholder.h>
#include <wr/coursefiles.h>
#include <wr/gamekind.h>
#include <wr/image.h>
#include <wr/jetski.h>
#include <wr/sprite.h>
#include <wr/wave.h>
#include <wr/waveBG.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMemCard.h>
#include <wr/wrPad.h>
#include <wr/wrjetskidraw.h>
#include <wr/MTHPMain.h>
#include <wr/soundstack.h>
#include <wr/wrAudioVisualizer.h>
#include <wr/wrMusic.h>
#include <wr/wrSaveData.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrStream.h>
#include <wr/wrTransition.h>
#include <musyx.h>

#include "wrMainMenuData.h"

// The front-end menus: the main menu, character select and customize, the multiplayer menus, course select, the
// audio settings, the records, the options, the memory card, rumble and password screens.

void PasswordEntryInit(void);
void PasswordEntryUpdate(void);
void PasswordEntryDraw(void);

// Not decompiled yet.
void ExitPasswordMenu(void);
void CourseSelectExhibitionUpdate(void);
void CourseSelectChampionshipUpdate(void);
void CourseSelectStuntModeUpdate(void);
void CourseSelectTimeAttackUpdate(void);
void CourseSelectMultiplayerUpdate(void);
void CourseSelectFreeRoamUpdate(void);
void MenuMovieFadeUpdate(void);
void SwitchToNextMenu(void);
void MainMenuGameModeSelectUpdate(void);
void MainMenuSubmenuUpdate(void);
void CharacterSelectUpdate(void);
void CharacterCustomizeUpdate(void);
void MultiplayerCharacterSelectUpdate(void);
void MultiplayerPlayerCountMenuUpdate_800a55cc(void);
void AudioSettingsUpdate(void);
void RecordsMenuUpdate(void);
void OptionsMenuUpdate(void);
void RumbleFeatureUpdate(void);
void MainMenuDraw(void);
void DrawCharacterSelectFadeIn(void);
void DrawCharacterSelectTransitionToCustomize(void);
void DrawCharacterSelectFadeOut(void);
void DrawCharacterSelect(void);
void DrawCharacterCustomize_maybeunused_800a1c74(void);
void DrawCharacterCustomize(void);
void MultiplayerCharacterSelectDraw(void);
void DrawExhibitionCourseSelectFadeIn(void);
void DrawExhibitionCourseSelectFadeOut(void);
void DrawExhibitionCourseSelect(void);
void DrawChampionshipMenuCourseSelectFadeIn(void);
void DrawChampionshipMenuCourseSelectFadeOut(void);
void DrawChampionshipMenuCourseSelect(void);
void DrawTimeAttackCourseSelectFadeIn(void);
void DrawTimeAttackCourseSelectFadeOut(void);
void DrawTimeAttackCourseSelect(void);
void DrawStuntModeCourseSelectFadeIn(void);
void DrawStuntModeCourseSelectFadeOut(void);
void DrawStuntModeCourseSelect(void);
void DrawFreeRoamCourseSelectFadeIn(void);
void DrawFreeRoamCourseSelectFadeOut(void);
void DrawFreeRoamCourseSelect(void);
void DrawMultiplayerCourseSelect(void);
void DrawMultiplayerStuntModeCourseSelect(void);
void AudioSettingsDraw(void);
void RecordsMenuDraw(void);
void UnusedOptionsDrawMaybe(void);
void MemoryCardDraw(void);
void RumbleFeatureDraw(void);
void PasswordDraw(void);
void ResetChampionshipProgress(void);
void EnterInitialMenu(void);
void InitCourseSelectAvailability(void);
void DrawMenuHeaderRect(u32 alpha);
void MainMenuGameModeListDraw(void);
void MainMenuSubmenuDraw(void);

extern OSHeapHandle MainHeap;
extern s32 NumPads;
extern s32 LoadFileInProgress;
extern f32 GameStateTimer;
extern s16 MemCardScreenActive;
extern s16 lbl_80691B50;
extern s16 PasswordAcceptedOrDolphinMode;
extern JetSki JetSkis[];
extern s32 RumbleEnabledMaybe;
extern s16 WeatherOrRaceIndex;
extern s16 MultiplayerActiveControllerBitfield;
extern s32 MultiplayerPortDroppedOut[4];
extern CourseFiles lbl_802C9FC4[10][21];
extern s16 IsExhibition;
extern s16 lbl_802CD2A0[10][3];
extern s16 lbl_80632A70[10][8];
extern u8* lbl_80690AA8;
extern char* MovieFilePathList[10][5][3];
extern s32 MenuFadeAlpha;
extern s32 MainMenuSubmenuOpen;
extern s32 ScreenTransitionFadeSpeed;
extern u32 ScreenTransitionFlags;
extern s16 TransitionStateMaybe;
extern s16 InCharacterCustomizeScreen;
extern u32 ButtonDownBitfield[4];
extern s16 lbl_8069173C;
extern f32 CharToCourseTransitionVal;
extern s16 SubmenuSelection;
extern s16 lbl_80691716;
extern s8 MainMenuSubmenuItemEnabled[8];
extern s16 MultiplayerCharSelectPlayerState[4];
extern s16 ChampionshipPodiumFinishes[3];
extern s16 NumUnlockedCoursesMaybe;
extern u8 MenuMusicTrackIdMaybe;
extern SND_VOICEID lbl_806917D8;
extern SND_VOICEID lbl_806917DC;
extern s32 MusicVolSetting;
extern s32 SfxVolSetting;
extern s32 VoiceVolSetting;
extern s32 SoundMode;
extern s32 lbl_806917E4;
extern s32 lbl_806917E8;
extern s32 lbl_806917EC;
extern s32 lbl_806917F0;
extern s32 lbl_806917E0;
extern s32 lbl_806917D4;
extern s16 lbl_806917D2;
extern u8 AudioSettTrackSelection;
extern s32 PlayerPadChan[4];
extern u32 GameStateFrameCounter;
extern s16 MultiplayerCharSelectCountdownActive;
extern s16 MultiplayerReadyArrowFrame[4];
extern u32 ChampionshipCareerPoints[4];
extern s16 lbl_80691460;
extern s16 lbl_8069170C;
extern s32 lbl_806917C8;
extern s32 lbl_80690FE8;
extern void* FrameBufCopy;
extern u8 SoundTestCheatEnabled;
extern s16 lbl_80690A34;
extern s16 lbl_806917A6;
extern u8 MenuJetSkiAlpha;
extern s32 lbl_80691760;
extern u8 SmthTopSpeedPoints[5];
extern s16 MainMenuSubmenuSlideX;
extern s16 MainMenuSubmenuFadeAlpha;
extern s16 lbl_80691796;
extern s16 GhostIconBobFrame;
extern s8 lbl_80691784[4];
extern s16 lbl_80691812;
extern s16 lbl_8069171C;
extern s16 lbl_80691722;
extern f32 lbl_80691748;
extern s16 lbl_806917C0;
extern s16 lbl_806917C2;
extern f32 lbl_806917C4;
// TODO: .data statics after CharacterStatBarValues (pooled from it in the original): the championship weather
// forecasts, one weather per race, for each career points bracket.
extern u8 ChampionshipForecastsLow[64][8];
extern u8 ChampionshipForecastsMid[64][8];
extern u8 ChampionshipForecastsHigh[64][8];
extern u8 ChampionshipForecastsRandom[10][8];
extern s16 lbl_8069171E;
extern u16 lbl_80691DBE;
extern u16 lbl_80691DC0[4];
extern s16 MenuFadeInLastPulseIdx;
extern s16 MenuFadeInDoneMaybe;
extern GXColor MenuTransitionOpacityR;
extern s16 MenuArrowBlinkFadingOut;
extern s16 MenuArrowBlinkAlpha;
extern f32 MenuArrowTransparencyVal;
extern s16 MenuFadeInOutVar;

extern s32 CurrentMenu;
extern s32 NextMenu;
extern Sprite* CurrentMenuSpritePtr;
extern Sprite* NextMenuSpritePtr;
extern s16 MenuTransitionState;
extern s16 RecordsTabSelectionMaybe;
extern s16 WentForwardBackwardInMenus;
extern f32 SavedGameStateTimer;
extern s8 CustomColorIdxPerCharArray[8];
extern s8 LooseTightPerCharArray[8];
extern s8 AccelSpeedPerCharArray[8];
extern s8 LastSubmenuSelectionPerGameKind[8];
extern s16 PasswordOptionUnlocked;
extern s16 RecordsDifficulty;
extern f32 RumbleMenuFloat;
extern s32 lbl_806917FC;
extern s16 lbl_80691800;
extern s32 MenuMovieState;
extern s16 RestoreJsrgeousPalettesOnMemCardExitMaybe;
extern s32 BackMenu;
extern Sprite* lbl_8069175C;

// .bss, 0x8062D028-0x80631EA0: statics first, then the globals in order of first use.
static s8 CourseInMode[12];
static s8 CourseInDifficulty[12];
static s16 MenuFadeInPulsePeaked[12];
static f32 MenuFadeInPulseValues[27];
static GXTexObj lbl_8062D0C4;
static GXTexObj lbl_8062D0E4;
static s8 lbl_8062D104[4][8]; // [player][character], reset to 0
static s8 lbl_8062D124[4][8]; // [player][character], reset to 5
static s8 lbl_8062D144[4][8]; // [player][character], reset to 5
CourseSelectDifficultyState CourseSelectStates[3];
MenuItemAnim lbl_8062D1B8[7];
MenuItemAnim lbl_8062D27C[8];
MenuItemAnim lbl_8062D35C;
MenuItemAnim lbl_8062D378[4];
u8 MultiplayerCustomColorTaken[8][4]; // [character][custom color]
s16 MultiplayerCharSelectStatBarsShown[40]; // TODO: layout unknown
JetSki JetSkisMenuSnapshot[4];
MenuItemAnim lbl_80631AC8[10];
MenuItemAnim lbl_80631BE0[10]; // TODO: layout unknown
MenuItemAnim lbl_80631CF8;
char CourseVariantUnlocked[10][21];
s16 lbl_80631DE8[10];
s16 lbl_80631DFC[10];
u8 lbl_80631E10[4][0x10]; // TODO: layout unknown, one per pad
f32 AudioSettingsSpeakerPulse[4];
GXTexObj lbl_80631E60;
u8 lbl_80631E80[0x1E];

// TODO: fabricated. It puts the globals in their order of first use until every function that uses one is written;
// remove it then, if the layout still matches without it.
static void BssOrderPlaceholder(void) {
    CourseSelectStates[0].courseSelection = 0;
    lbl_8062D1B8[0].state = 0;
    lbl_8062D27C[0].state = 0;
    lbl_8062D35C.state = 0;
    lbl_8062D378[0].state = 0;
    MultiplayerCustomColorTaken[0][0] = 0;
    MultiplayerCharSelectStatBarsShown[0] = 0;
    JetSkisMenuSnapshot[0].gravityY = 0.0f;
    lbl_80631AC8[0].state = 0;
    lbl_80631BE0[0].state = 0;
    lbl_80631CF8.state = 0;
    CourseVariantUnlocked[0][0] = 0;
    lbl_80631DE8[0] = 0;
    lbl_80631DFC[0] = 0;
    lbl_80631E10[0][0] = 0;
    AudioSettingsSpeakerPulse[0] = 0.0f;
    lbl_80631E60.dummy[0] = 0;
}

void MenuItemsHighlightInit(MenuItemAnim* items, s16 count, s16 selected) {
    s32 i;

    for (i = 0; i < count; i++) {
        items->speed = 0.05f;
        items->shakeWaterPending = 0;
        items->sfxPlayed = 0;
        items->unk18 = 0;
        if (i == selected) {
            items->progress = 0.0f;
            items->value = 1.0f;
            items->state = 0;
        } else {
            items->progress = 1.0f;
            items->value = 0.75f;
            items->state = 2;
        }
        items++;
    }
}

void MenuItemsTransitionOutUpdateMaybe(MenuItemAnim* items, s16 count, s16 selected) {
    s32 frame;
    s32 i;

    if (CharToCourseTransitionVal < 20.0) {
        if (1.0f == CharToCourseTransitionVal) {
            items[selected].shakeWaterPending = 1;
        }
        items[selected].progress = 0.1f * CharToCourseTransitionVal;
        if (CharToCourseTransitionVal > 10.0f) {
            items[selected].value = 0.75f + 0.25f * ((10.0f - (CharToCourseTransitionVal - 10.0f)) / 10.0f);
        } else {
            items[selected].value = 1.0f;
        }
    } else {
        frame = (s32)CharToCourseTransitionVal - 20;
        frame = frame >= 40 ? 39 : frame;
        for (i = 0; i < count; i++) {
            if (CurrentMenu == 1) {
                items[i].value = lbl_8017239C[i][frame];
            } else {
                items[i].value = lbl_8017289C[i][frame];
            }
            if (0.1f == items[i].value) {
                items[i].progress = 0.0f;
            }
        }
    }
}

void MenuItemsTransitionInUpdateMaybe(MenuItemAnim* items, s16 count, s16 selected) {
    f32 t;
    s32 i;

    if (CharToCourseTransitionVal > 80.0f) {
        if (items[selected].state == 0) {
            items[selected].progress += items[selected].speed;
            items[selected].progress = items[selected].progress > 1.0f ? 1.0f : items[selected].progress;
            if (1.0f == items[selected].progress) {
                items[selected].value = 0.75f;
                items[selected].state = 2;
                items[selected].sfxPlayed = 1;
            }
        }
    } else {
        t = CharToCourseTransitionVal - 70.0f;
        for (i = 0; i < count; i++) {
            items[i].progress = 0.1f * t;
            items[i].value = 0.75f * (t / 10.0f);
        }
    }
}

void MenuFadeInUpdate(void) {
    s32 i;

    for (i = 0; i <= MenuFadeInLastPulseIdx; i++) {
        if (MenuFadeInPulsePeaked[i] == 0) {
            MenuFadeInPulseValues[i] += 0.1f;
            if (MenuFadeInPulseValues[i] >= 1.4f) {
                MenuFadeInPulseValues[i] = 1.4f;
                MenuFadeInPulsePeaked[i] = 1;
            }
        } else {
            MenuFadeInPulseValues[i] -= 0.1f;
            if (MenuFadeInPulseValues[i] <= 1.0f) {
                MenuFadeInPulseValues[i] = 1.0f;
            }
        }
    }
    MenuFadeInOutVar += 20;
    if (MenuFadeInOutVar >= 255) {
        MenuFadeInOutVar = 255;
        if (MenuFadeInPulseValues[MenuFadeInLastPulseIdx] == 1.0f && MenuFadeInPulsePeaked[MenuFadeInLastPulseIdx] != 0) {
            MenuTransitionState = 1;
            MenuFadeInDoneMaybe = 1;
        }
    }
    MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
    MenuArrowTransparencyVal = 0.0f;
}

void ExitCurrentMenu(void) {
    switch (CurrentMenu) {
    case 0:
        ExitMainMenu();
        break;
    case 1:
        ExitCharacterSelectMenu();
        break;
    case 2:
        ExitCharacterCustomizeMenu();
        break;
    case 3:
        ExitMultiplayerCharacterSelectMenu();
        break;
    case 6:
        ExitMultiplayerPlayerCountMenuMaybe();
        break;
    case 4:
        ExitCourseSelectMenu();
        break;
    case 9:
        ExitAudioSettingsMenu();
        break;
    case 10:
        ExitRecordsMenu();
        break;
    case 11:
        ExitOptionsMenu();
        break;
    case 12:
        ExitMemoryCardMenu();
        break;
    case 13:
        ExitRumbleFeatureMenu();
        break;
    case 14:
        ExitPasswordMenu();
        break;
    }
}

// TODO: the original loads the paths with lwzx (ours: add, lwz) and sign-extends difficulty after the free roam
// overrides, which hints at an s16, but s16 gets a copy of it and many more register differences than s32.
char* GetCourseMovieFilePath(void) {
    s32 difficulty;
    s16 course;
    s16 weather;

    difficulty = GameKind.difficulty;
    course = CourseMenuOrder[CourseSelectStates[difficulty].courseSelection];
    if (IsExhibition) {
        return "Movies/dolphin.mvm";
    }
    if (course == 3 && lbl_80632A70[course][WeatherOrRaceIndex] == 19) {
        return "Movies/mfnight.mvm";
    }
    if (GameKind.kind == 4) {
        weather = lbl_802C9FC4[course][20].weatherType;
        if (course == 1) {
            difficulty = 2;
        } else if (course == 8) {
            difficulty = 2;
        } else if (course == 6) {
            difficulty = 1;
        } else if (course == 3) {
            difficulty = 2;
        }
        return MovieFilePathList[course][weather][difficulty];
    }
    if (GameKind.kind == 2 || (GameKind.unk10 == 1 && GameKind.kind == 3)) {
        return MovieFilePathList[course][lbl_802C9FC4[course][lbl_802CD2A0[course][difficulty]].weatherType][difficulty];
    }
    return MovieFilePathList[course][lbl_80690AA8[WeatherOrRaceIndex]][difficulty];
}

void GetCourseSfxEnvIdsMaybe_8009b9e0(s16 race, s16* waves, s16* weather) {
    CourseSelectDifficultyState* state;
    s16 course;
    s16 variant;

    state = &CourseSelectStates[GameKind.difficulty];
    if (IsExhibition) {
        *waves = 2;
        *weather = 0;
        return;
    }
    if (PasswordAcceptedOrDolphinMode && GameKind.kind != 0) {
        *weather = lbl_802C9FC4[GameKind.course][GameKind.weather].weatherType;
        *waves = lbl_802C9FC4[GameKind.course][GameKind.weather].field4_0x3d;
        return;
    }
    course = CourseMenuOrder[state->courseSelection];
    if (GameKind.kind == 2 || (GameKind.kind == 3 && GameKind.unk10 == 1)) {
        variant = lbl_802CD2A0[course][GameKind.difficulty];
        *weather = lbl_802C9FC4[course][variant].weatherType;
    } else {
        variant = lbl_80632A70[course][race];
        *weather = lbl_80690AA8[race];
    }
    *waves = lbl_802C9FC4[course][variant].field4_0x3d;
}

void AssignCpuCharacters(s32 numHumans) {
    s32 available[8];
    s32 i;
    s32 c;

    for (i = 0; i < 8; i++) {
        available[i] = TRUE;
    }
    for (i = 0; i < numHumans; i++) {
        available[JetSkis[i].character] = FALSE;
        JetSkis[i].dragginess = 5;
    }
    if (GameKind.kind != 3) {
        for (; i < 8; i++) {
            for (c = 0; ; c++) {
                if (available[c]) {
                    JetSkis[i].committedCharacter = c;
                    JetSkis[i].character = c;
                    JetSkis[i].dragginess = 5;
                    JetSkis[i].accelSpeed = 5;
                    JetSkis[i].looseTight = 5;
                    available[c] = FALSE;
                    break;
                }
            }
        }
    }
}

// TODO: the original loads CourseInDifficulty[course] before the champCourseRaced test, and loads champCourseRaced with
// lhzx (compared unsigned).
s32 CourseSelectCycleCourse(s16 dir) {
    CourseSelectDifficultyState* state;
    s16 start;
    s16 course;
    s32 tries;

    state = &CourseSelectStates[GameKind.difficulty];
    start = state->courseSelection;
    tries = 0;
    while (TRUE) {
        state->courseSelection += dir;
        if (tries > 10) {
            state->courseSelection = start;
            OSReport("There is no more course to play, why am I here?");
            return 0;
        }
        if (GameKind.kind != 0) {
            if (state->courseSelection < 0) {
                state->courseSelection = 7;
            } else if (state->courseSelection > 7) {
                state->courseSelection = 0;
            }
        } else {
            if (state->courseSelection < 1) {
                state->courseSelection = 8;
            } else if (state->courseSelection > 8) {
                state->courseSelection = 1;
            }
        }
        course = CourseMenuOrder[state->courseSelection];
        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == 1 &&
            CourseInDifficulty[course] == 1) {
            return 1;
        }
        tries++;
    }
}

void fn_8009C78C(void) {
}

void MenuArrowBlinkUpdate(void) {
    if (MenuFadeInPulseValues[10] < 1.0f) {
        MenuFadeInPulseValues[10] += 0.05f;
        if (MenuFadeInPulseValues[10] > 1.0f) {
            MenuFadeInPulseValues[10] = 1.0f;
        }
    }
    if (MenuArrowBlinkFadingOut) {
        MenuArrowBlinkAlpha -= 20;
        if (MenuArrowBlinkAlpha <= 50) {
            MenuArrowBlinkAlpha = 50;
            MenuArrowBlinkFadingOut = 0;
        }
    } else {
        MenuArrowBlinkAlpha += 20;
        if (MenuArrowBlinkAlpha >= 255) {
            MenuArrowBlinkAlpha = 255;
            MenuArrowBlinkFadingOut = 1;
        }
    }
    MenuArrowTransparencyVal = (MenuArrowBlinkAlpha - 50.0f) / 205.0f;
}

void GoToMainMenu(void) {
    s32 i;
    s32 j;

    OSCheckHeap(MainHeap);
    GhostIconBobFrame = 0;
    MultiplayerActiveControllerBitfield = 0;
    MultiplayerPortDroppedOut[0] = MultiplayerPortDroppedOut[1] = MultiplayerPortDroppedOut[2] =
        MultiplayerPortDroppedOut[3] = 0;
    IsExhibition = 0;
    for (i = 0; i < 4; i++) {
        lbl_80691784[i] = i;
        for (j = 0; j < 8; j++) {
            lbl_8062D104[i][j] = 0;
            lbl_8062D124[i][j] = 5;
            lbl_8062D144[i][j] = 5;
        }
    }
    lbl_80691812 = 0;
    lbl_80691796 = 120;
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        LoadMenuSprite(&CurrentMenuSpritePtr, "MENUMODE.TPL", -1);
    }
    MainMenuSubmenuOpen = 0;
    SavedGameStateTimer = GameStateTimer;
    BackMenu = -1;
    MainMenuSubmenuSlideX = 0;
    GameKind.difficulty = 0;
    SubmenuSelection = 0;
    for (i = 1; i < 4; i++) {
        JetSkis[i].accelSpeed = 5;
        JetSkis[i].looseTight = 5;
    }
    if (PasswordAcceptedOrDolphinMode != 0) {
        PasswordAcceptedOrDolphinMode = 0;
        ResetGameDataToDefaults();
        GameKind.kind = 6;
    }
    MenuItemsHighlightInit(lbl_8062D1B8, 7, GameKind.kind);
}

void ExitMainMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

void MainMenuMoveSubmenuSelection(s16 dir) {
    s16 prev;

    prev = SubmenuSelection;
    SubmenuSelection += dir;
    SubmenuSelection = SubmenuSelection < 0 ? lbl_80691716 - 1 : SubmenuSelection;
    SubmenuSelection = SubmenuSelection >= lbl_80691716 ? 0 : SubmenuSelection;
    while (!MainMenuSubmenuItemEnabled[SubmenuSelection]) {
        SubmenuSelection += dir;
        SubmenuSelection = SubmenuSelection < 0 ? lbl_80691716 - 1 : SubmenuSelection;
        SubmenuSelection = SubmenuSelection >= lbl_80691716 ? 0 : SubmenuSelection;
        if (SubmenuSelection == prev) {
            SubmenuSelection = prev;
            break;
        }
    }
    if (GameKind.kind != 6) {
        LastSubmenuSelectionPerGameKind[GameKind.kind] = SubmenuSelection;
    }
    if (SubmenuSelection != prev) {
        PlaySfx(0x92, 0x7F, 0x40);
        MenuArrowBlinkAlpha = 235;
        MenuArrowBlinkFadingOut = 0;
        MenuArrowTransparencyVal = 0.0f;
    }
}

// TODO: frame-only: the original's frame is 8 bytes bigger.
void MainMenuDraw(void) {
    s32 savedFadeAlpha;

    WaveBGDraw();
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 0x22;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 23.0f);
    CurrentMenuSpritePtr->descriptor = 0x21;
    if (MainMenuSubmenuSlideX >= 200) {
        lbl_80691796 -= 10;
        lbl_80691796 = lbl_80691796 < 0 ? 0 : lbl_80691796;
    } else if (MainMenuSubmenuSlideX == 0) {
        lbl_80691796 += 10;
        lbl_80691796 = lbl_80691796 > 120 ? 120 : lbl_80691796;
    }
    CurrentMenuSpritePtr->alpha = lbl_80691796;
    DrawSpriteOnWater(CurrentMenuSpritePtr, 0x22, 0x90, 1.0f);
    CurrentMenuSpritePtr->alpha = 0xFF;
    MainMenuGameModeListDraw();
    if (MainMenuSubmenuOpen == 1) {
        MainMenuSubmenuSlideX += 50;
        if (MainMenuSubmenuSlideX >= 293) {
            MainMenuSubmenuSlideX = 293;
        } else {
            MenuArrowBlinkAlpha = 235;
            MenuArrowBlinkFadingOut = 0;
            MenuArrowTransparencyVal = 0.0f;
        }
        if (MainMenuSubmenuSlideX == 293) {
            savedFadeAlpha = MenuFadeAlpha;
            if (MenuTransitionState < 4) {
                MenuFadeAlpha = MainMenuSubmenuFadeAlpha;
            }
            MainMenuSubmenuDraw();
            MenuFadeAlpha = savedFadeAlpha;
        }
    } else if (MainMenuSubmenuOpen == 0) {
        MainMenuSubmenuSlideX -= 50;
        if (MainMenuSubmenuSlideX < 0) {
            MainMenuSubmenuSlideX = 0;
        }
    }
}

// TODO: frame-only: the original's frame is 0x28, ours 0x18.
void GoToCharacterSelectMenu(void) {
    OSCheckHeap(MainHeap);
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        LoadMenuSprite(&CurrentMenuSpritePtr, "MENU1CHR.TPL", -1);
    }
    BackMenu = 0;
    SavedGameStateTimer = GameStateTimer;
    lbl_8069171E = 0;
    StopTHPVideoAndFree();
    MenuMovieState = 0;
    MenuTransitionOpacityR.a = 0;
    lbl_80691DBE = 0;
    lbl_80691DC0[0] = 0;
    lbl_80690A34 = 0xFF;
    lbl_806917A6 = JetSkis[0].character;
    JetSkis[0].customColorIdx = CustomColorIdxPerCharArray[JetSkis[0].character];
    JetSkis[0].accelSpeed = AccelSpeedPerCharArray[JetSkis[0].character];
    JetSkis[0].looseTight = LooseTightPerCharArray[JetSkis[0].character];
    LoadMenuJetSkiIfNeeded();
    MenuJetSkiAlpha = MenuFadeInOutVar;
    lbl_80691760 = 15;
    if (GetPlayingMusicFileIdx() < 0x10) {
        FadeOutMusic(15);
    }
    SmthTopSpeedPoints[0] = 0;
    SmthTopSpeedPoints[1] = 0;
    SmthTopSpeedPoints[2] = 0;
    SmthTopSpeedPoints[3] = 0;
    SmthTopSpeedPoints[4] = 0;
    MenuItemsHighlightInit(lbl_8062D27C, 8, JetSkis[0].character);
    if (lbl_8069170C == 0) {
        MenuItemsHighlightInit(&lbl_8062D35C, 1, JetSkis[0].character);
        lbl_8062D35C.unk16 = JetSkis[0].character;
        lbl_8062D35C.progress = 0.0f;
        lbl_8062D35C.value = 1.0f;
        lbl_8062D35C.state = 0;
    } else {
        MenuItemsHighlightInit(&lbl_8062D35C, 1, JetSkis[0].character);
        lbl_8062D35C.state = 3;
    }
}

void ExitCharacterSelectMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    StopTHPVideoAndFree();
    FreeCharacterSelectRiderDataMaybe();
    OSCheckHeap(MainHeap);
}

void DrawCharacterSelectIconRow(void) {
    s32 i;
    s32 x;

    x = 70;
    CurrentMenuSpritePtr->alpha = 120;
    for (i = 0; i < 8; i++) {
        if (lbl_8062D27C[i].state != 0) {
            CurrentMenuSpritePtr->descriptor = 16;
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, lbl_8062D27C[i].progress, lbl_8062D27C[i].value);
            CurrentMenuSpritePtr->descriptor = lbl_80172DBC[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, lbl_8062D27C[i].progress, lbl_8062D27C[i].value);
        }
        x += 60;
    }
    x = 70;
    CurrentMenuSpritePtr->alpha = 255;
    for (i = 0; i < 8; i++) {
        if (lbl_8062D27C[i].state == 0) {
            CurrentMenuSpritePtr->descriptor = 16;
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, lbl_8062D27C[i].progress, lbl_8062D27C[i].value);
            CurrentMenuSpritePtr->descriptor = lbl_80172DBC[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, lbl_8062D27C[i].progress, lbl_8062D27C[i].value);
            if (lbl_8062D27C[i].shakeWaterPending) {
                ShakeWaveBGWater(x + 35, 404, 45, 100);
                lbl_8062D27C[i].shakeWaterPending = 0;
            }
        }
        x += 60;
    }
}

void DrawCharacterSelectIconRowDimmed(void) {
    s32 i;
    s32 x;

    x = 70;
    CurrentMenuSpritePtr->alpha = 120;
    for (i = 0; i < 8; i++) {
        CurrentMenuSpritePtr->descriptor = 16;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, lbl_8062D27C[i].progress, lbl_8062D27C[i].value);
        CurrentMenuSpritePtr->descriptor = lbl_80172DBC[i];
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, lbl_8062D27C[i].progress, lbl_8062D27C[i].value);
        if (lbl_8062D27C[i].shakeWaterPending) {
            ShakeWaveBGWater(x + 35, 404, 45, 100);
            lbl_8062D27C[i].shakeWaterPending = 0;
        }
        x += 60;
    }
    CurrentMenuSpritePtr->alpha = 255;
}

void GoToCharacterCustomizeMenu(void) {
    OSCheckHeap(MainHeap);
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        LoadMenuSprite(&CurrentMenuSpritePtr, "MENU1CST.TPL", -1);
    }
    RecordsTabSelectionMaybe = 0;
    SavedGameStateTimer = GameStateTimer;
    lbl_8069171E = 0;
    BackMenu = 1;
    JetSkis[0].looseTight = LooseTightPerCharArray[JetSkis[0].character];
    JetSkis[0].accelSpeed = AccelSpeedPerCharArray[JetSkis[0].character];
    lbl_80691DBE = 0;
    lbl_80691DC0[0] = 0;
    MenuItemsHighlightInit(lbl_8062D378, 4, JetSkis[0].customColorIdx);
    LoadMenuJetSkiIfNeeded();
}

void ExitCharacterCustomizeMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    FreeCharacterSelectRiderDataMaybe();
    OSCheckHeap(MainHeap);
}

void ExitMultiplayerCharacterSelectMenu(void) {
    s32 i;
    s32 bit;

    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (NextMenu == 4) {
        MultiplayerActiveControllerBitfield = 0;
        for (i = 0, bit = 1; i < 4; i++, bit <<= 1) {
            if (MultiplayerCharSelectPlayerState[i] == 2 && MultiplayerPortDroppedOut[i] == 0) {
                MultiplayerActiveControllerBitfield |= bit;
            }
        }
    }
    OSCheckHeap(MainHeap);
}

void MultiplayerCharacterSelectWaitReady(s32 port) {
    JetSki* jetski;
    s32 ready;
    s32 i;

    if (ButtonDownBitfield[port] & 0x100) {
        return;
    }
    if (ButtonDownBitfield[port] & 0x200) {
        jetski = &JetSkis[PlayerPadChan[port]];
        MultiplayerCustomColorTaken[jetski->character][jetski->customColorIdx] = 0;
        if (MultiplayerCharSelectCountdownActive == 0 || GameStateTimer - SavedGameStateTimer > 0.5f) {
            PlaySfx(0x17, 0x7F, 0x40);
            MultiplayerCharSelectPlayerState[PlayerPadChan[port]] = 1;
            for (i = ready = 0; i < 4; i++) {
                if (MultiplayerCharSelectPlayerState[i] == 2) {
                    ready++;
                }
            }
            if (ready < 2) {
                MultiplayerCharSelectCountdownActive = 0;
            }
        }
    } else if (GameStateFrameCounter & 1) {
        MultiplayerReadyArrowFrame[PlayerPadChan[port]]++;
        MultiplayerReadyArrowFrame[PlayerPadChan[port]] =
            MultiplayerReadyArrowFrame[PlayerPadChan[port]] >= 8 ? 0 : MultiplayerReadyArrowFrame[PlayerPadChan[port]];
    }
}

void DrawMultiplayerCharSelectDividerLines(void) {
    GXColor color = { 0x00, 0x00, 0x00, 0xFF };

    color.a = MenuTransitionState == 1 ? color.a : MenuFadeInOutVar;
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetLineWidth(12, GX_TO_ZERO);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXBegin(GX_LINES, GX_VTXFMT0, 2);
    GXPosition2f32(1.0f, 267.0f);
    GXPosition2f32(640.0f, 267.0f);
    GXBegin(GX_LINES, GX_VTXFMT0, 2);
    GXPosition2f32(320.0f, 87.0f);
    GXPosition2f32(320.0f, 480.0f);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetLineWidth(6, GX_TO_ZERO);
}

void GoToMultiplayerPlayerCountMenuMaybe(void) {
    OSCheckHeap(MainHeap);
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        LoadMenuSprite(&CurrentMenuSpritePtr, "MENUNUMP.TPL", -1);
    }
    GameKind.numPlayers = NumPads;
    BackMenu = 0;
    SavedGameStateTimer = GameStateTimer;
}

void ExitMultiplayerPlayerCountMenuMaybe(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

// TODO: in case 2 the original loads the floats before the sprite pointer and stores the alpha after the multiply.
// MenuDraw calls this function where ours is inlined, so the original has more than 15 statements: something is
// missing.
void MultiplayerPlayerCountMenuUpdate_800a55cc(void) {
    if (MenuTransitionState == 0) {
        MenuFadeInUpdate();
    } else if (MenuTransitionState == 4) {
        MenuFadeInOutVar -= 10;
        if (MenuFadeInOutVar <= 0) {
            MenuFadeInOutVar = 0;
            if (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0) {
                if (WentForwardBackwardInMenus == 1) {
                    MenuTransitionState = 5;
                } else {
                    MenuTransitionState = 6;
                }
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
    } else if (MenuTransitionState == 2) {
        lbl_8069173C--;
        if (lbl_8069173C == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        NextMenu = 3;
        GameKind.numCharacters = GameKind.numPlayers;
    } else if (MenuTransitionState == 6) {
        NextMenu = BackMenu;
    } else if (ButtonDownBitfield[0] & PAD_BUTTON_A) {
        PlaySfx(0x18, 0x7F, 0x40);
        lbl_8069173C = 1;
        MenuTransitionState = 2;
    } else if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
        PlaySfx(0x17, 0x7F, 0x40);
        MenuTransitionState = 4;
        WentForwardBackwardInMenus = 2;
        LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
    } else {
        ResetControllerAssignments();
    }
}

void UnknownMenu6Draw(void) {
    s32 blink;

    Setup2DRenderState();
    CurrentMenuSpritePtr->descriptor = CurrentMenuSpritePtr->texNumDescriptors - 1;
    CurrentMenuSpritePtr->alpha = 255;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 0.0f);
    if (MenuTransitionState == 1) {
        MenuArrowBlinkUpdate();
        CurrentMenuSpritePtr->alpha = MenuArrowBlinkAlpha;
        CurrentMenuSpritePtr->descriptor = GameKind.numPlayers - 1;
    } else if (MenuTransitionState == 2) {
        CurrentMenuSpritePtr->alpha = 255;
        blink = 10.0f * GameStateTimer;
        if (blink & 1) {
            CurrentMenuSpritePtr->descriptor = GameKind.numPlayers - 1;
        }
    }
}

// TODO: frame-only: the original's frame is 8 bytes bigger.
void GoToCourseSelectMenu(void) {
    CourseSelectDifficultyState* state;

    state = &CourseSelectStates[GameKind.difficulty];
    OSCheckHeap(MainHeap);
    if (GameKind.kind == 3 && GameKind.unk10 == 1) {
        GameKind.difficulty = 0;
        state = &CourseSelectStates[GameKind.difficulty];
    }
    GhostIconBobFrame = 0;
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        LoadMenuSprite(&CurrentMenuSpritePtr, "MENUCRS.TPL", -1);
    }
    if (GameKind.kind == 7) {
        GameKind.numCharacters = 8;
        GameKind.kind = 0;
    }
    if (GameKind.kind != 0) {
        WeatherOrRaceIndex = 0;
    }
    SavedGameStateTimer = GameStateTimer;
    lbl_8069171C = 0;
    lbl_80691722 = 0;
    lbl_80691748 = 0.0f;
    MenuFadeInOutVar = 0;
    lbl_806917C0 = 0;
    lbl_806917C4 = 1.0f;
    lbl_806917C2 = WeatherOrRaceIndex * 27 + 156;
    state->courseSelection = 0;
    InitCourseSelectAvailability();
    BackMenu = GameKind.kind == 3 ? 3 : 1;
    MenuItemsHighlightInit(lbl_80631AC8, 10, state->courseSelection);
    MenuItemsHighlightInit(lbl_80631BE0, 10, WeatherOrRaceIndex);
    MenuItemsHighlightInit(&lbl_80631CF8, 1, state->courseSelection);
    lbl_80631CF8.unk16 = state->courseSelection;
    lbl_80631CF8.state = 3;
    LoadTPHMovie(GetCourseMovieFilePath(), 1);
    MenuMovieState = 0;
    MenuTransitionOpacityR.a = 0;
}

void ExitCourseSelectMenu(void) {
    while (GXReadDrawSync() != 0xB000) {
    }
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (GameKind.kind == 0 && WentForwardBackwardInMenus == 2) {
        ResetChampionshipProgress();
    }
    StopTHPVideoAndFree();
    OSCheckHeap(MainHeap);
}

// TODO: registers differ (the loop counter and the u8 weather), as in IsWeatherAvailableForCourse.
s32 HasUnlockedCourseVariantForWeatherMaybe(s32 course) {
    s16 first;
    s16 count;
    s16 i;

    if (GameKind.difficulty == 0) {
        first = 0;
        count = 5;
    } else if (GameKind.difficulty == 1) {
        first = 5;
        count = 7;
    } else {
        first = 12;
        count = 8;
    }
    for (i = first; i < first + count; i++) {
        if ((u8)WeatherOrRaceIndex == lbl_802C9FC4[course][i].weatherType && CourseVariantUnlocked[course][i] == 1) {
            return 1;
        }
    }
    return 0;
}

// TODO: 2 lines: the original sign-extends prev again (extsh) before it restores it.
void CourseSelectCycleWeather(s16 dir) {
    s32 prev;
    CourseSelectDifficultyState* state;
    s32 tries;

    tries = 0;
    prev = WeatherOrRaceIndex;
    state = &CourseSelectStates[GameKind.difficulty];
    WeatherOrRaceIndex += dir;
    WeatherOrRaceIndex = WeatherOrRaceIndex < 0 ? 4 : WeatherOrRaceIndex;
    WeatherOrRaceIndex = WeatherOrRaceIndex > 4 ? 0 : WeatherOrRaceIndex;
    while (!IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], WeatherOrRaceIndex)) {
        WeatherOrRaceIndex += dir;
        WeatherOrRaceIndex = WeatherOrRaceIndex < 0 ? 4 : WeatherOrRaceIndex;
        WeatherOrRaceIndex = WeatherOrRaceIndex > 4 ? 0 : WeatherOrRaceIndex;
        tries++;
        if (tries >= 5) {
            WeatherOrRaceIndex = prev;
            break;
        }
    }
    if (WeatherOrRaceIndex != prev) {
        PlaySfx(0xBC, 0x7F, 0x40);
        MenuMovieStartFadeOut();
    }
}

void CourseSelectUpdate(void) {
    s32 prevState;

    prevState = MenuTransitionState;
    switch (GameKind.kind) {
    case 0:
    case 7:
        if (IsExhibition == 1) {
            CourseSelectExhibitionUpdate();
        } else {
            CourseSelectChampionshipUpdate();
        }
        break;
    case 2:
        CourseSelectStuntModeUpdate();
        break;
    case 1:
        CourseSelectTimeAttackUpdate();
        break;
    case 3:
        CourseSelectMultiplayerUpdate();
        break;
    case 4:
        CourseSelectFreeRoamUpdate();
        break;
    case 5:
    case 6:
    default:
        OSPanic("wrMainMenu.c", 9407, "don't mess with game kind");
        break;
    }
    if ((prevState == 0 && MenuTransitionState == 1) || (prevState == 8 && MenuTransitionState == 1)) {
        MenuMovieState = 1;
    }
    MenuMovieFadeUpdate();
}

// TODO: registers differ: the original keeps the files pointer in r3 and the counter in r5, and converts weather later.
// weather is s16, not u8: CourseSelectCycleWeather passes WeatherOrRaceIndex with no clrlwi.
s32 IsWeatherAvailableForCourse(s32 course, s16 weather) {
    s16 first;
    s16 count;
    s16 i;

    if (GameKind.difficulty == 0) {
        first = 0;
        count = 5;
    } else if (GameKind.difficulty == 1) {
        first = 5;
        count = 7;
    } else {
        first = 12;
        count = 8;
    }
    for (i = first; i < first + count; i++) {
        if ((u8)weather == lbl_802C9FC4[course][i].weatherType && CourseVariantUnlocked[course][i] == 1) {
            return 1;
        }
    }
    return 0;
}

// TODO: the frames of the six weather fade functions are 0x20 bytes bigger than ours (the original's float
// conversion temps are at 0x30), and no local here explains it.
// TODO: registers: the original keeps x in r8 and the difficulty in r9, ours the other way round.
void DrawStuntModeCourseSelectWeatherFadeIn(void) {
    CourseSelectDifficultyState* state;
    s16 course;
    s16 weather;
    s16 x;

    if (CharToCourseTransitionVal < 80.0f) {
        x = WeatherIconSlideX[(s32)CharToCourseTransitionVal - 70];
    } else {
        x = 0;
    }
    state = &CourseSelectStates[GameKind.difficulty];
    course = CourseMenuOrder[state->courseSelection];
    weather = lbl_802C9FC4[course][lbl_802CD2A0[course][GameKind.difficulty]].weatherType;
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + 83, 178.0f);
    if (CharToCourseTransitionVal > 30.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

// TODO: the original converts t to an int twice before the compare (two stack slots); ours converts again in the
// else branch.
void DrawStuntModeCourseSelectWeatherFadeOut(void) {
    CourseSelectDifficultyState* state;
    s16 course;
    s16 weather;
    s16 x;
    f32 t;

    if (CharToCourseTransitionVal > 60.0f) {
        t = CharToCourseTransitionVal - 60.0f;
        if (10 - (s32)t < 0) {
            x = WeatherIconSlideX[0];
        } else {
            x = WeatherIconSlideX[10 - (s32)t];
        }
    } else {
        x = 0;
    }
    state = &CourseSelectStates[GameKind.difficulty];
    course = CourseMenuOrder[state->courseSelection];
    weather = lbl_802C9FC4[course][lbl_802CD2A0[course][GameKind.difficulty]].weatherType;
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + 83, 178.0f);
    if (CharToCourseTransitionVal < 60.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

void DrawExhibitionCourseSelectWeatherFadeIn(void) {
    s16 waves;
    s16 weather;
    s16 x;

    if (CharToCourseTransitionVal < 80.0f) {
        x = WeatherIconSlideX[(s32)CharToCourseTransitionVal - 70];
    } else {
        x = 0;
    }
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + 83, 178.0f);
    if (CharToCourseTransitionVal > 30.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

// TODO: the original converts t to an int twice before the compare (two stack slots); ours converts again in the
// else branch.
void DrawExhibitionCourseSelectWeatherFadeOut(void) {
    s16 waves;
    s16 weather;
    s16 x;
    f32 t;

    if (CharToCourseTransitionVal > 60.0f) {
        t = CharToCourseTransitionVal - 60.0f;
        if (10 - (s32)t < 0) {
            x = WeatherIconSlideX[0];
        } else {
            x = WeatherIconSlideX[10 - (s32)t];
        }
    } else {
        x = 0;
    }
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + 83, 178.0f);
    if (CharToCourseTransitionVal < 60.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

void DrawFreeRoamCourseSelectWeatherFadeIn(void) {
    CourseSelectDifficultyState* state;
    s16 weather;
    s16 x;

    if (CharToCourseTransitionVal < 80.0f) {
        x = WeatherIconSlideX[(s32)CharToCourseTransitionVal - 70];
    } else {
        x = 0;
    }
    state = &CourseSelectStates[GameKind.difficulty];
    weather = lbl_802C9FC4[CourseMenuOrder[state->courseSelection]][20].weatherType;
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + 83, 178.0f);
    if (CharToCourseTransitionVal > 30.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

// TODO: the original converts t to an int twice before the compare (two stack slots); ours converts again in the
// else branch.
void DrawFreeRoamCourseSelectWeatherFadeOut(void) {
    CourseSelectDifficultyState* state;
    s16 weather;
    s16 x;
    f32 t;

    if (CharToCourseTransitionVal > 60.0f) {
        t = CharToCourseTransitionVal - 60.0f;
        if (10 - (s32)t < 0) {
            x = WeatherIconSlideX[0];
        } else {
            x = WeatherIconSlideX[10 - (s32)t];
        }
    } else {
        x = 0;
    }
    state = &CourseSelectStates[GameKind.difficulty];
    weather = lbl_802C9FC4[CourseMenuOrder[state->courseSelection]][20].weatherType;
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + 83, 178.0f);
    if (CharToCourseTransitionVal < 60.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

void CourseSelectDraw(void) {
    switch (GameKind.kind) {
    case 0:
    case 7:
        if (IsExhibition == 1) {
            if (MenuTransitionState == 8) {
                DrawExhibitionCourseSelectFadeIn();
            } else if (MenuTransitionState == 9 || MenuTransitionState == 11) {
                DrawExhibitionCourseSelectFadeOut();
            } else {
                DrawExhibitionCourseSelect();
            }
        } else {
            if (MenuTransitionState == 8) {
                DrawChampionshipMenuCourseSelectFadeIn();
            } else if (MenuTransitionState == 9 || MenuTransitionState == 11) {
                DrawChampionshipMenuCourseSelectFadeOut();
            } else {
                DrawChampionshipMenuCourseSelect();
            }
        }
        break;
    case 1:
        if (MenuTransitionState == 8) {
            DrawTimeAttackCourseSelectFadeIn();
        } else if (MenuTransitionState == 9 || MenuTransitionState == 11) {
            DrawTimeAttackCourseSelectFadeOut();
        } else {
            DrawTimeAttackCourseSelect();
        }
        break;
    case 2:
        if (MenuTransitionState == 8) {
            DrawStuntModeCourseSelectFadeIn();
        } else if (MenuTransitionState == 9 || MenuTransitionState == 11) {
            DrawStuntModeCourseSelectFadeOut();
        } else {
            DrawStuntModeCourseSelect();
        }
        break;
    case 4:
        if (MenuTransitionState == 8) {
            DrawFreeRoamCourseSelectFadeIn();
        } else if (MenuTransitionState == 9 || MenuTransitionState == 11) {
            DrawFreeRoamCourseSelectFadeOut();
        } else {
            DrawFreeRoamCourseSelect();
        }
        break;
    case 3:
        if (GameKind.unk10 == 0) {
            DrawMultiplayerCourseSelect();
        } else {
            DrawMultiplayerStuntModeCourseSelect();
        }
        break;
    default:
        OSReport("DRAW COURSE MENU: Who are you %d?\n", GameKind.kind);
        DrawTimeAttackCourseSelect();
        break;
    }
}

void SetNextMenu(s32 menu, s32 unused) {
    NextMenu = menu;
}

// TODO: frame-only: the original's frame is 8 bytes bigger (the color at 0x18, ours at 0x10).
void InitCourseMenu(void) {
    GXColor black = { 0, 0, 0, 0xFF };
    s32 track;

    lbl_80691460 = 0;
    InCharacterCustomizeScreen = 0;
    lbl_8069170C = 0;
    LoadSoundStateStack(3, -1);
    WaveBGInit();
    lbl_806917C8 = OSCheckHeap(MainHeap);
    lbl_80690FE8 = 0;
    WentForwardBackwardInMenus = 1;
    NextMenuSpritePtr = NULL;
    InCharacterCustomizeScreen = 0;
    EnterInitialMenu();
    GXSetCopyClear(black, 0xFFFFFF);
    GXSetFog(GX_FOG_NONE, 0.0f, 0.0f, 0.0f, 0.0f, black);
    if ((FrameBufCopy = OSAlloc(GXGetTexBufferSize(389, 279, GX_TF_RGB565, GX_FALSE, 0))) == NULL) {
        OSPanic("wrMainMenu.c", 13626, "sInitCourseMenu: error, cannot allocate memory for the frame buffer copy\n");
    }
    GXInitTexObj(&lbl_8062D0C4, FrameBufCopy, 389, 279, GX_TF_RGB565, GX_CLAMP, GX_CLAMP, GX_FALSE);
    if (GetPlayingMusicFileIdx() != 0x28 || GameKind.kind != 0) {
        if (GameKind.numPlayers > 1 || CurrentMenu == 0) {
            PlayMusicStream(MenuMusicTrackIdMaybe, -1, 0, 1);
        } else {
            track = JetSkis[0].character + 0x10;
            if (SoundTestCheatEnabled) {
                track = 0xF;
            }
            PlayMusicStream(track, -1, 0, 1);
        }
    }
}

void MenuMovieStartFadeOut(void) {
    if (MenuMovieState != 7 && MenuMovieState != 9 && MenuMovieState != 12 && MenuMovieState != 10 &&
        MenuMovieState != 11) {
        if (MenuMovieState != 3) {
            MenuMovieState = 5;
        } else {
            MenuMovieState = 6;
        }
    }
}

void MenuUpdate(void) {
    if (CurrentMenu != 14 && CurrentMenu != 12) {
        UpdateButtonBitmasks();
    }
    if (NextMenu != -1 && CurrentMenu != 15) {
        SwitchToNextMenu();
    }
    WaveBGUpdate();
    if (MenuTransitionState == 7) {
        return;
    }
    switch (CurrentMenu) {
    case 15:
        ScreenTransitionFadeSpeed = 10;
        break;
    case 0:
        switch (MainMenuSubmenuOpen) {
        case 0:
            MainMenuGameModeSelectUpdate();
            break;
        case 1:
            MainMenuSubmenuUpdate();
            break;
        default:
            MainMenuSubmenuOpen = 0;
            MainMenuGameModeSelectUpdate();
            break;
        }
        break;
    case 1:
        CharacterSelectUpdate();
        break;
    case 2:
        CharacterCustomizeUpdate();
        break;
    case 3:
        MultiplayerCharacterSelectUpdate();
        break;
    case 6:
        MultiplayerPlayerCountMenuUpdate_800a55cc();
        break;
    case 4:
        CourseSelectUpdate();
        break;
    case 9:
        AudioSettingsUpdate();
        break;
    case 10:
        RecordsMenuUpdate();
        break;
    case 11:
        OptionsMenuUpdate();
        break;
    case 12:
        MemoryCardMenuUpdate();
        break;
    case 13:
        RumbleFeatureUpdate();
        break;
    case 14:
        PasswordMenuUpdate();
        break;
    }
}

// TODO: the original calls UnknownMenu6Draw, ours inlines it (see there).
void MenuDraw(void) {
    MenuFadeAlpha = MenuFadeInOutVar;
    switch (CurrentMenu) {
    case 15:
        WaveBGDraw();
        break;
    case 0:
        MainMenuDraw();
        break;
    case 1:
        if (MenuTransitionState == 8) {
            DrawCharacterSelectFadeIn();
        } else if (InCharacterCustomizeScreen) {
            DrawCharacterSelectTransitionToCustomize();
        } else if (MenuTransitionState == 9 || MenuTransitionState == 10) {
            DrawCharacterSelectFadeOut();
        } else {
            DrawCharacterSelect();
        }
        break;
    case 2:
        if (MenuTransitionState == 9 || MenuTransitionState == 10) {
            DrawCharacterCustomize_maybeunused_800a1c74();
        } else {
            DrawCharacterCustomize();
        }
        break;
    case 3:
        MultiplayerCharacterSelectDraw();
        break;
    case 6:
        UnknownMenu6Draw();
        break;
    case 4:
        CourseSelectDraw();
        break;
    case 9:
        AudioSettingsDraw();
        break;
    case 10:
        RecordsMenuDraw();
        break;
    case 11:
        UnusedOptionsDrawMaybe();
        break;
    case 12:
        MemoryCardDraw();
        break;
    case 13:
        RumbleFeatureDraw();
        break;
    case 14:
        PasswordDraw();
        break;
    }
    MenuFadeAlpha = 255;
    if (TransitionStateMaybe == 12 || (ScreenTransitionFlags & 0x80000000)) {
        InvokeScreenTransitionFunction();
    } else {
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    }
}

void ResetGameModeMenuSettings(void) {
    s32 i;

    for (i = 0; i < 8; i++) {
        CustomColorIdxPerCharArray[i] = 0;
        LooseTightPerCharArray[i] = 5;
        AccelSpeedPerCharArray[i] = 5;
    }
    for (i = 0; i < 5; i++) {
        LastSubmenuSelectionPerGameKind[i] = 0;
    }
    GameKind.difficulty = 0;
    GameKind.kind = 0;
    GameKind.numPlayers = 1;
    GameKind.numCharacters = 8;
    GameKind.course = 1;
    WeatherOrRaceIndex = 0;
    NextMenu = -1;
    MultiplayerActiveControllerBitfield = 0;
    MultiplayerPortDroppedOut[0] = MultiplayerPortDroppedOut[1] = MultiplayerPortDroppedOut[2] =
        MultiplayerPortDroppedOut[3] = 0;
    PasswordOptionUnlocked = 0;
}

void ResetCharacterAndControllerMenuSettings(void) {
    s32 i;

    for (i = 0; i < 8; i++) {
        CustomColorIdxPerCharArray[i] = 0;
        LooseTightPerCharArray[i] = 5;
        AccelSpeedPerCharArray[i] = 5;
    }
    JetSkis[0].character = 0;
    MultiplayerActiveControllerBitfield = 0;
    MultiplayerPortDroppedOut[0] = MultiplayerPortDroppedOut[1] = MultiplayerPortDroppedOut[2] =
        MultiplayerPortDroppedOut[3] = 0;
    for (i = 0; i < 5; i++) {
        LastSubmenuSelectionPerGameKind[i] = 0;
    }
    RestoreJsrgeousPalettesOnMemCardExitMaybe = 1;
}

// TODO: the original reads the forecast tables from a pooled .data base (CharacterStatBarValues + 0xF4...), so it
// waits for this TU's .data; its frame is 0x40 (ours 0x20) and it keeps the difficulty in r30.
void PickChampionshipWeatherForecast(void) {
    u32* points;
    u8(*forecasts)[8];
    u8 idx;

    points = &ChampionshipCareerPoints[GameKind.difficulty];
    if (*points < 300) {
        forecasts = ChampionshipForecastsLow;
        idx = 64.0f * (*points / 300.0f);
    } else if (*points < 1000) {
        forecasts = ChampionshipForecastsMid;
        idx = 64.0f * ((*points - 300) / 700.0f);
    } else if (*points < 7000) {
        forecasts = ChampionshipForecastsHigh;
        if (*points >= 7000) {
            *points = 6999;
        }
        idx = 64.0f * ((*points - 1000) / 6000.0f);
    } else {
        forecasts = ChampionshipForecastsRandom;
        idx = rand() % 10;
    }
    lbl_80690AA8 = forecasts[idx];
}

// TODO: the original's frame is 8 bytes bigger, and it loads the -1 for lbl_806917D8 into r0 and the 0 into r3.
void GoToAudioSettingsMenu(void) {
    s32 i;

    OSCheckHeap(MainHeap);
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    lbl_806917E4 = MusicVolSetting;
    lbl_806917E8 = SfxVolSetting;
    lbl_806917EC = VoiceVolSetting;
    lbl_806917F0 = SoundMode;
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        SavedGameStateTimer = GameStateTimer;
    }
    BackMenu = 0;
    RecordsTabSelectionMaybe = 0;
    AudioSettTrackSelection = 0;
    lbl_806917D2 = 0;
    for (i = 0; i < 4; i++) {
        AudioSettingsSpeakerPulse[i] = rand() / (f32)RAND_MAX;
    }
    lbl_806917E0 = SoundMode;
    FadeOutMusic(15);
    LoadSoundStateStack(5, 0);
    StreamAlloc(127);
    AudioVisualizerInit(392, 64);
    lbl_806917D8 = -1;
    lbl_806917D4 = 0;
    lbl_806917DC = -1;
    SaveConfirmPopupInit();
}

void ExitAudioSettingsMenu(void) {
    SaveConfirmPopupFree();
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    StreamDeactivate();
    StreamFree();
    AudioVisualizerFree();
    LoadSoundStateStack(3, 0);
    PlayMusicStream(MenuMusicTrackIdMaybe, -1, 0, 1);
    if (lbl_806917D8 != -1 || SndFXCheck(lbl_806917D8) != -1) {
        SndFXKeyOff(lbl_806917D8);
        lbl_806917D8 = -1;
    }
    if (lbl_806917DC != -1 || SndFXCheck(lbl_806917DC) != -1) {
        SndFXKeyOff(lbl_806917DC);
        lbl_806917DC = -1;
    }
    StopSoundQueueHeadEntry();
    OSCheckHeap(MainHeap);
}

void RecordsSetupCourseListMaybe(void) {
    CourseSelectDifficultyState* state;
    int i;

    state = &CourseSelectStates[RecordsDifficulty];
    for (i = 0; i < 10; i++) {
        CourseInMode[i] = 1;
        CourseInDifficulty[i] = 1;
    }
    CourseInMode[9] = 0;
    CourseInMode[5] = 0;
    CourseInMode[0] = 0;
    switch (RecordsDifficulty) {
    case 0:
        state->courseSelection = 1;
        CourseInMode[6] = 0;
        CourseInMode[3] = 0;
        NumUnlockedCoursesMaybe = 5;
        break;
    case 1:
        state->courseSelection = 1;
        CourseInMode[3] = 0;
        NumUnlockedCoursesMaybe = 6;
        break;
    case 2:
        state->courseSelection = 1;
        NumUnlockedCoursesMaybe = 7;
        break;
    }
    if (ChampionshipPodiumFinishes[0] == 0) {
        CourseInDifficulty[8] = 0;
        CourseInDifficulty[6] = 0;
        CourseInDifficulty[3] = 0;
    } else if (ChampionshipPodiumFinishes[1] == 0) {
        CourseInDifficulty[6] = 0;
        CourseInDifficulty[3] = 0;
    } else if (ChampionshipPodiumFinishes[2] == 0) {
        CourseInDifficulty[3] = 0;
    }
}

// TODO: the original loads both CourseInMode[course] and CourseInDifficulty[course] (and sign-extends both) before the
// first compare; s8 locals for them get the loads but not the extsb order.
s32 RecordsCycleCourse(s16 dir) {
    CourseSelectDifficultyState* state;
    s16 start;
    s16 course;
    s32 tries;

    state = &CourseSelectStates[RecordsDifficulty];
    start = state->courseSelection;
    tries = 0;
    while (TRUE) {
        state->courseSelection += dir;
        if (state->courseSelection == start) {
            return 0;
        }
        if (state->courseSelection < 0) {
            state->courseSelection = 7;
        } else if (state->courseSelection > 7) {
            state->courseSelection = 0;
        }
        course = CourseMenuOrder[state->courseSelection];
        if (CourseInMode[course] == 1 && CourseInDifficulty[course] == 1) {
            return 1;
        }
        if (tries > 8) {
            return 0;
        }
        tries++;
    }
}

void fn_800B2898(void) {
}

// TODO: frame-only: the original's frame is 0x18, ours 0x10.
void GoToRecordsMenu(void) {
    CourseSelectDifficultyState* state;

    OSCheckHeap(MainHeap);
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        LoadMenuSprite(&CurrentMenuSpritePtr, "MENUREC.TPL", -1);
    }
    BackMenu = 0;
    SavedGameStateTimer = GameStateTimer;
    RecordsDifficulty = 0;
    RecordsTabSelectionMaybe = 0;
    lbl_8069171E = 0;
    state = &CourseSelectStates[RecordsDifficulty];
    RecordsSetupCourseListMaybe();
    LoadGameDataFromSaveSlot();
    MenuItemsHighlightInit(lbl_80631AC8, 10, state->courseSelection);
    MenuItemsHighlightInit(&lbl_80631CF8, 1, state->courseSelection);
    lbl_80631CF8.unk16 = state->courseSelection;
}

void ExitRecordsMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    CourseSelectStates[GameKind.difficulty].courseSelection = 1;
    OSCheckHeap(MainHeap);
}

void GoToOptionsMenu(void) {
    OSCheckHeap(MainHeap);
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    LoadMenuSprite(&CurrentMenuSpritePtr, "MENUOPTS.TPL", -1);
    BackMenu = 0;
    SavedGameStateTimer = GameStateTimer;
    RecordsTabSelectionMaybe = 0;
    NextMenu = 0;
}

void ExitOptionsMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

void OptionsMenuUpdate(void) {
    if (MenuTransitionState == 0) {
        MenuFadeInUpdate();
    } else if (MenuTransitionState == 4) {
        MenuFadeInOutVar -= 10;
        if (MenuFadeInOutVar <= 0) {
            MenuFadeInOutVar = 0;
            if (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0) {
                if (WentForwardBackwardInMenus == 1) {
                    MenuTransitionState = 5;
                } else {
                    MenuTransitionState = 6;
                }
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
    } else if (MenuTransitionState == 2) {
        lbl_8069173C--;
        if (lbl_8069173C == 0) {
            MenuTransitionState = 5;
        }
    } else if (MenuTransitionState == 5) {
        NextMenu = BackMenu;
    } else {
        MenuArrowBlinkUpdate();
        if (ButtonDownBitfield[0] & PAD_BUTTON_A) {
            PlaySfx(0x18, 0x7F, 0x40);
            lbl_8069173C = 1;
            MenuTransitionState = 2;
        } else if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(0x17, 0x7F, 0x40);
            NextMenu = BackMenu;
        }
    }
}

void UnusedOptionsDrawMaybe(void) {
    WaveBGDraw();
    Setup2DRenderState();
    CurrentMenuSpritePtr->descriptor = CurrentMenuSpritePtr->texNumDescriptors - 3;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 20.0f, 50.0f);
}

void GoToMemoryCardMenu(void) {
    MemCardInit();
    LoadJsrtplusVariant0AllCharacters();
    BackMenu = 0;
    RestoreJsrgeousPalettesOnMemCardExitMaybe = 0;
}

void ExitMemoryCardMenu(void) {
    MemCardEnd();
    FreeJsrtplusAllCharacters(RestoreJsrgeousPalettesOnMemCardExitMaybe);
}

void MemoryCardMenuUpdate(void) {
    MemCardUpdate();
    if (MemCardScreenActive == 0 && LoadFileInProgress == 0) {
        MenuTransitionState = 7;
        LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
        NextMenu = BackMenu;
    }
}

void MemoryCardDraw(void) {
    WaveBGDraw();
    MemCardDraw();
}

void GoToRumbleFeatureMenu(void) {
    PAD_STACK(4);

    OSCheckHeap(MainHeap);
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        LoadMenuSprite(&CurrentMenuSpritePtr, "MENURUMB.TPL", -1);
    }
    SavedGameStateTimer = GameStateTimer;
    BackMenu = 0;
    RumbleMenuFloat = 0.0f;
    RecordsTabSelectionMaybe = 0;
    lbl_80691800 = 0;
    lbl_806917FC = RumbleEnabledMaybe;
    TEXGetGXTexObjFromPalette(CurrentMenuSpritePtr->texPalette, &lbl_80631E60, 1);
    WaveLinearizeTexData(&lbl_80631E60);
    SaveConfirmPopupInit();
}

void ExitRumbleFeatureMenu(void) {
    SaveConfirmPopupFree();
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

void GoToPasswordMenu(void) {
    PasswordEntryInit();
    BackMenu = 0;
}

void PasswordMenuUpdate(void) {
    PasswordEntryUpdate();
    if (lbl_80691B50 == 0) {
        if (PasswordAcceptedOrDolphinMode != 0) {
            MenuTransitionState = 7;
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            NextMenu = 1;
        } else {
            MenuTransitionState = 7;
            LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
            NextMenu = BackMenu;
        }
    }
}

void PasswordDraw(void) {
    WaveBGDraw();
    PasswordEntryDraw();
}

void InitMaskTexture(TEXPalettePtr pal) {
    InitSpriteFromTexPalette(&lbl_8069175C, pal, "mask.tpl");
    TEXGetGXTexObjFromPalette(lbl_8069175C->texPalette, &lbl_8062D0E4, 0);
}
