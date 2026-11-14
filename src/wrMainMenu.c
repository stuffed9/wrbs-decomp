#include <dolphin.h>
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
#include <wr/wrjetskidraw.h>
#include <wr/MTHPMain.h>

// The front-end menus: the main menu, character select and customize, the multiplayer menus, course select, the
// audio settings, the records, the options, the memory card, rumble and password screens.

void PasswordEntryInit(void);
void PasswordEntryUpdate(void);
void PasswordEntryDraw(void);

// Not decompiled yet.
void ExitMultiplayerCharacterSelectMenu(void);
void ExitAudioSettingsMenu(void);
void ExitPasswordMenu(void);
void ResetChampionshipProgress(void);

extern OSHeapHandle MainHeap;
extern s32 NumPads;
extern s32 LoadFileInProgress;
extern f32 GameStateTimer;
extern s16 MemCardScreenActive;
extern s16 lbl_80691B50;
extern s16 PasswordAcceptedOrDolphinMode;
extern CourseSelectDifficultyState CourseSelectStates[3];
extern JetSki JetSkis[];
extern s32 RumbleEnabledMaybe;
extern s16 WeatherOrRaceIndex;
extern s16 MultiplayerActiveControllerBitfield;
extern s32 MultiplayerPortDroppedOut[4];
extern char CourseVariantUnlocked[10][21];
extern CourseFiles lbl_802C9FC4[10][21];
extern const s16 CourseMenuOrder[];
extern s8 CourseInModeAndDifficulty[4][12]; // TODO: only rows 0 and 1 are read here
extern GXTexObj lbl_80631E60;

extern s32 CurrentMenu;
extern s32 NextMenu;
extern Sprite* CurrentMenuSpritePtr;
extern Sprite* NextMenuSpritePtr;
extern s16 MenuTransitionState;
extern s16 RecordsTabSelectionMaybe;
extern s16 WentForwardBackwardInMenus;
extern f32 SavedGameStateTimer;
extern u8 CustomColorIdxPerCharArray[8];
extern u8 LooseTightPerCharArray[8];
extern u8 AccelSpeedPerCharArray[8];
extern u8 LastSubmenuSelectionPerGameKind[8];
extern s16 PasswordOptionUnlocked;
extern s16 RecordsDifficulty;
extern f32 RumbleMenuFloat;
extern s32 lbl_806917FC;
extern s16 lbl_80691800;
extern s32 MenuMovieState;
extern s16 RestoreJsrgeousPalettesOnMemCardExitMaybe;
extern s32 BackMenu;
extern Sprite* lbl_8069175C;
extern GXTexObj lbl_8062D0E4[4];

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

void fn_8009C78C(void) {
}

void ExitMainMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

void ExitCharacterSelectMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    StopTHPVideoAndFree();
    FreeCharacterSelectRiderDataMaybe();
    OSCheckHeap(MainHeap);
}

void ExitCharacterCustomizeMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    FreeCharacterSelectRiderDataMaybe();
    OSCheckHeap(MainHeap);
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

// TODO: registers differ: the original keeps the files pointer in r3 and the counter in r5, and converts weather later.
s32 IsWeatherAvailableForCourse(s32 course, u8 weather) {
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
        if (weather == lbl_802C9FC4[course][i].weatherType && CourseVariantUnlocked[course][i] == 1) {
            return 1;
        }
    }
    return 0;
}

void SetNextMenu(s32 menu, s32 unused) {
    NextMenu = menu;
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

// TODO: the original addresses CourseSelectStates from the pooled base CourseInModeAndDifficulty (+0x13C), so it waits
// for this TU's .bss; it also loads both CourseInModeAndDifficulty bytes (with extsb) before the first compare.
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
        if (CourseInModeAndDifficulty[0][course] == 1 && CourseInModeAndDifficulty[1][course] == 1) {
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
    TEXGetGXTexObjFromPalette(lbl_8069175C->texPalette, lbl_8062D0E4, 0);
}
