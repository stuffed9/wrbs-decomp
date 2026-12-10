#ifndef WR_WRMAINMENU_H
#define WR_WRMAINMENU_H

// Functions of wrMainMenu.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/coursefiles.h>

// The highlight animation of one item of a menu list.
typedef struct MenuItemAnim {
    s32 state; // 0x0: 0 selected, 2 not selected
    s32 sfxPlayed; // 0x4
    f32 speed; // 0x8
    f32 value; // 0xC
    f32 progress; // 0x10
    s16 shakeWaterPending; // 0x14
    s16 unk16; // 0x16
    s16 unk18; // 0x18
    u8 unk1A[0x1C - 0x1A];
} MenuItemAnim; // 0x1C

void MenuItemsHighlightInit(MenuItemAnim* items, s16 count, s16 selected);
void MenuItemsTransitionOutUpdateMaybe(MenuItemAnim* items, s16 count, s16 selected);
void MenuItemsTransitionInUpdateMaybe(MenuItemAnim* items, s16 count, s16 selected);
void MenuFadeInUpdate(void);
void ExitCurrentMenu(void);
s32 CourseSelectCycleCourse(s16 dir);
void MenuArrowBlinkUpdate(void);
void MainMenuMoveSubmenuSelection(s16 dir);
void DrawCharacterSelectIconRow(void);
void DrawCharacterSelectIconRowDimmed(void);
void ExitMainMenu(void);
void ExitCharacterSelectMenu(void);
void GoToCharacterCustomizeMenu(void);
void ExitCharacterCustomizeMenu(void);
void ExitMultiplayerCharacterSelectMenu(void);
void GoToMultiplayerPlayerCountMenuMaybe(void);
void ExitMultiplayerPlayerCountMenuMaybe(void);
void UnknownMenu6Draw(void);
void ExitCourseSelectMenu(void);
s32 HasUnlockedCourseVariantForWeatherMaybe(s32 course);
void CourseSelectCycleWeather(s16 dir);
s32 IsWeatherAvailableForCourse(s32 course, s32 weather);
void SetNextMenu(s32 menu, s32 unused);
void MenuMovieStartFadeOut(void);
void ExitAudioSettingsMenu(void);
void RecordsSetupCourseListMaybe(void);
s32 RecordsCycleCourse(s16 dir);
void GoToRecordsMenu(void);
void ExitRecordsMenu(void);
void GoToOptionsMenu(void);
void ExitOptionsMenu(void);
void GoToMemoryCardMenu(void);
void ExitMemoryCardMenu(void);
void MemoryCardMenuUpdate(void);
void GoToRumbleFeatureMenu(void);
void ExitRumbleFeatureMenu(void);
void GoToPasswordMenu(void);
void PasswordMenuUpdate(void);
void InitMaskTexture(TEXPalettePtr pal);
char* GetCourseMovieFilePath(void);
void GetCourseSfxEnvIdsMaybe_8009b9e0(s16 race, s16* waves, s16* weather);
void MenuUpdate(void);
void MenuDraw(void);
void ResetGameModeMenuSettings(void);
void ResetCharacterAndControllerMenuSettings(void);
void CourseSelectUpdate(void);
void OptionsMenuUpdate(void);
void DrawMultiplayerCharSelectDividerLines(void);
void GoToAudioSettingsMenu(void);
void MultiplayerCharacterSelectWaitReady(s32 port);
void PickChampionshipWeatherForecast(void);
void MultiplayerPlayerCountMenuUpdate_800a55cc(void);
void CourseSelectDraw(void);
void InitCourseMenu(void);
void GoToCharacterSelectMenu(void);
void MainMenuDraw(void);
void AssignCpuCharacters(s32 numHumans);
void GoToMainMenu(void);
void GoToCourseSelectMenu(void);
void UpdateButtonBitmasks(void);
void CourseMenuEnd(void);

extern CourseSelectDifficultyState CourseSelectStates[3];
extern char CourseVariantUnlocked[10][21];
extern s16 ChampionshipCourseRank[10];
extern s16 ChampionshipRaceCourse[10];
extern u8 UnusedSaveData[0x1E];
extern u8 DefaultForecast[8]; // race i has weather type i, up to 4: for the modes where the player picks the weather
extern s32 NextMenu;
extern s16 lbl_8069170E;
extern s32 CurrentMenu;
extern s16 NumCoursesForMode;
extern s16 MenuEnteredFromPause;
extern s16 ChampionshipCleared[4]; // [difficulty], unlocks Arctic Bay, La Razza Canal, Strongwater Keep outside the championship
extern s16 MultiplayerActiveControllerBitfield;
extern s32 DolphinParkCleared;

#endif // WR_WRMAINMENU_H
