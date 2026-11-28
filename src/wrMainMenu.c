#include <dolphin.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <placeholder.h>
#include <wr/coursefiles.h>
#include <wr/gamekind.h>
#include <wr/gamestate.h>
#include <wr/guitext.h>
#include <wr/image.h>
#include <wr/jetski.h>
#include <wr/sprite.h>
#include <wr/timerecord.h>
#include <wr/wave.h>
#include <wr/waveBG.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMemCard.h>
#include <wr/wrPad.h>
#include <wr/wrRumble.h>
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

// Defined later in the file, or not decompiled yet.
void ExitPasswordMenu(void);
void CourseSelectExhibitionUpdate(void);
void CourseSelectChampionshipUpdate(void);
void CourseSelectStuntModeUpdate(void);
void CourseSelectTimeAttackUpdate(void);
void CourseSelectMultiplayerUpdate(void);
void CourseSelectFreeRoamUpdate(void);
void MenuMovieFadeUpdate(void);
s32 SwitchToNextMenu(void);
void GoToMultiplayerCharacterSelectMenu(void);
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
void DrawCharacterCustomizeFadeOut(void);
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
s32 InitCourseSelectAvailability(void);
void ConfigureGameModeMenu(void);
void MainMenuApplySubmenuSelection(void);
void MainMenuMoveSubmenuSelection(s16 dir);
void DrawMenuHeaderRect(u32 alpha);
void MainMenuGameModeListDraw(void);
void MainMenuSubmenuDraw(void);
void DrawWeatherSelector(void);
void DrawMultiplayerCharSelectCustomizePanel(s32 port);
void DrawMultiplayerCharSelectPickPanel(s32 port);
void PickWeatherVariantPerCourse(void);
void RecordsDrawStuntScores(void);
void RecordsDrawTimeAttack(void);
void DrawWeatherSelectorFadeIn(void);
void DrawWeatherSelectorFadeOut(void);
void DrawChampionshipDayWeatherTable(void);
void DrawChampionshipDayWeatherTableFadeIn(void);
void DrawChampionshipDayWeatherTableFadeOut(void);
void DrawChampionshipCourseIcons(void);
void AudioSettingsDrawSpeakers(void);
void AudioSettingsDrawValues(void);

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
extern s16 NumCoursesForMode;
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
extern s32 ButtonDownBitfield[4];
extern u32 ButtonPressedBitfield[4];
extern u32 PreviousButtonBitfield[4];
extern PADStatus PadStatus[4];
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
extern u8 AudioSettingsSpeakerLevels[4];
extern s8 AudioSettTrackSelection;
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
extern s8 SmthTopSpeedPoints[5];
extern s16 MainMenuSubmenuSlideX;
extern s16 MainMenuSubmenuFadeAlpha;
extern s16 lbl_80691796;
extern s16 GhostIconBobFrame;
extern s8 lbl_80691784[4];
extern s16 lbl_80691812;
extern s16 GhostPromptActive; // time attack: the "race the saved ghost?" prompt is open
extern s16 GhostPromptYes; // its answer, copied to IsGhostDataLoadedMaybe
extern f32 lbl_80691748;
extern TimeRecord BestTimeRecordsNormal[10][3];
extern TimeRecord BestTimeRecordsHard[10][3];
extern TimeRecord BestTimeRecordsExpert[10][3];
extern TimeRecord StuntRecordsNormal[10][3];
extern TimeRecord StuntRecordsHard[10][3];
extern TimeRecord StuntRecordsExpert[10][3];
extern TimeRecord BestLapRecordsNormal[10];
extern TimeRecord BestLapRecordsHard[10];
extern TimeRecord BestLapRecordsExpert[10];
extern const s16 ChampionshipPointsPerRank[10];
extern const s16 ChampionshipQualifyingPoints[3][8];
extern u8 AssignedPadChanMask;
extern u8* MusicFileDefaultVolumes;
extern u8 SoundTestCheatCharacter;
extern const CharacterVoices lbl_8016DC28[];
extern s32 ChampionshipScore[8];
extern s32 lbl_80632B60[8];
extern s8 lbl_80690FE4;
extern s16 lbl_80691864;
extern s16 lbl_80691B54;
extern s16 lbl_80691B56;
extern s16 lbl_80691B58;
extern s16 lbl_80691B5A;
void PasswordEntryEnd(void);
// Not wrRace.h's s32: ExitPasswordMenu stores the result with no extsh, so this file's own prototype was probably
// s16, while the definition in wrRace.c only matches as s32. Don't include wrRace.h here, it would conflict.
s16 GetWeatherIndexForDifficulty(s16 difficulty, s32 weather);
extern s16 lbl_80691708;
extern s16 lbl_8069170A;
extern s16 lbl_806917C0;
extern s16 lbl_806917C2;
extern f32 lbl_806917C4;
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
extern s16 MultiplayerCustomizeCursorRow[4];
extern s16 MultiplayerCharSelectUseSnapshot;
extern f32 SinTable[4096];
extern s16 lbl_806917A8;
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
extern s32 lbl_80691804;
extern s32 DolphinParkCleared;
extern s16 NormalChampionshipCleared[4];
extern s32 lbl_80690FF0;
extern u8 lbl_80690A08[8];
extern s16 lbl_80691B00[4];
extern s32 MenuMovieState;
extern s16 MenuMovieFadeTimer;
extern s16 RestoreJsrgeousPalettesOnMemCardExitMaybe;
extern s32 BackMenu;
extern Sprite* lbl_8069175C;
extern s32 NextGameState;
extern s32 IsGhostDataLoadedMaybe;
extern s16 LoadedGhostCourseId;
extern s16 LoadedGhostWeather;
extern s16 LoadedGhostDifficulty;
extern f32 SpriteScale;

// .data starts here, at 0x802D67E0: the stat bars of the character select, [character][stat].
static s16 CharacterStatBarValues[8][5] = {
    { 9, 6, 9, 6, 8 }, { 12, 3, 4, 4, 10 }, { 3, 12, 6, 11, 3 }, { 6, 8, 12, 9, 6 },
    { 8, 7, 8, 7, 7 }, { 11, 4, 5, 5, 12 }, { 4, 10, 7, 12, 4 }, { 7, 9, 11, 8, 5 },
};

// The custom colors of the character select, [character][color].
static u32 CustomColorSwatchColors[8][4] = {
    { 0xFF0909FF, 0x0E69FFFF, 0xC7C7C7FF, 0xFFDE00FF },
    { 0x01EE07FF, 0xFF7E2CFF, 0x006EE4FF, 0xF9F400FF },
    { 0xF20034FF, 0xFFE12DFF, 0xAF23F0FF, 0xFF820AFF },
    { 0xFBDB00FF, 0x002AF6FF, 0xF60016FF, 0x8901E8FF },
    { 0xB302F9FF, 0x024DF9FF, 0x00B03BFF, 0xCB1C1CFF },
    { 0x2D48DAFF, 0xF02525FF, 0x7E1696FF, 0xFF6E1AFF },
    { 0x003AB2FF, 0x722D86FF, 0x37862DFF, 0xAE0505FF },
    { 0xED0000FF, 0x4696FFFF, 0xD278FFFF, 0x32C850FF },
};

// fabricated name: no code reads it; its only long name, "Cloudy-Rainy", comes first in .data.
static char* WeatherDebugNames[5] = { "Sunny", "Cloudy", "Cloudy-Rainy", "Rainy", "Stormy" };

// The championship weather forecasts, one weather per race, for each career points bracket.
static u8 ChampionshipForecastsLow[64][8] = {
    { 0, 0, 1, 3, 0, 0, 0, 0 }, { 0, 0, 1, 0, 0, 0, 0, 0 }, { 0, 1, 0, 3, 0, 0, 0, 0 }, { 0, 0, 1, 0, 3, 0, 0, 0 },
    { 0, 3, 0, 1, 3, 0, 0, 0 }, { 0, 1, 0, 0, 1, 0, 0, 0 }, { 1, 0, 3, 0, 0, 0, 0, 0 }, { 0, 3, 0, 1, 3, 0, 0, 0 },
    { 0, 1, 0, 3, 0, 0, 0, 0 }, { 1, 1, 0, 1, 0, 0, 0, 0 }, { 0, 3, 0, 1, 1, 0, 0, 0 }, { 0, 1, 0, 3, 0, 0, 0, 0 },
    { 1, 0, 1, 0, 3, 0, 0, 0 }, { 1, 0, 0, 3, 0, 0, 0, 0 }, { 0, 0, 0, 1, 3, 0, 0, 0 }, { 0, 1, 0, 0, 0, 0, 0, 0 },
    { 0, 0, 0, 0, 0, 0, 0, 0 }, { 0, 1, 0, 0, 3, 0, 0, 0 }, { 3, 3, 1, 0, 0, 0, 0, 0 }, { 0, 0, 0, 1, 0, 0, 0, 0 },
    { 0, 3, 0, 0, 1, 0, 0, 0 }, { 3, 0, 1, 0, 0, 0, 0, 0 }, { 0, 1, 1, 1, 1, 0, 0, 0 }, { 0, 1, 0, 1, 0, 0, 0, 0 },
    { 3, 0, 1, 0, 1, 0, 0, 0 }, { 0, 0, 0, 0, 0, 0, 0, 0 }, { 1, 0, 0, 1, 0, 0, 0, 0 }, { 0, 0, 1, 3, 1, 0, 0, 0 },
    { 0, 1, 0, 1, 3, 0, 0, 1 }, { 0, 1, 1, 1, 0, 0, 0, 0 }, { 0, 0, 3, 1, 0, 0, 0, 0 }, { 1, 3, 0, 0, 1, 0, 1, 0 },
    { 0, 1, 2, 0, 1, 3, 1, 0 }, { 2, 0, 1, 0, 0, 0, 1, 0 }, { 0, 0, 2, 0, 3, 3, 1, 1 }, { 2, 3, 0, 0, 4, 0, 3, 2 },
    { 1, 1, 4, 0, 0, 3, 3, 0 }, { 0, 0, 1, 0, 0, 0, 3, 3 }, { 2, 0, 4, 3, 0, 3, 3, 1 }, { 0, 2, 4, 0, 2, 0, 3, 0 },
    { 0, 0, 2, 2, 0, 1, 3, 3 }, { 2, 0, 4, 0, 1, 0, 3, 0 }, { 0, 1, 0, 2, 4, 1, 3, 2 }, { 1, 0, 1, 0, 2, 0, 2, 0 },
    { 0, 2, 4, 1, 0, 2, 2, 1 }, { 1, 0, 0, 2, 0, 0, 2, 1 }, { 0, 1, 4, 0, 2, 2, 2, 2 }, { 2, 0, 1, 4, 0, 0, 2, 0 },
    { 0, 0, 0, 1, 1, 2, 2, 3 }, { 0, 2, 0, 4, 2, 0, 2, 0 }, { 2, 0, 4, 0, 0, 2, 0, 0 }, { 0, 2, 4, 1, 0, 0, 2, 0 },
    { 0, 0, 1, 0, 3, 0, 0, 2 }, { 1, 1, 0, 3, 0, 3, 1, 3 }, { 0, 1, 1, 0, 0, 4, 0, 0 }, { 1, 0, 1, 1, 0, 0, 0, 1 },
    { 2, 0, 0, 1, 1, 0, 0, 0 }, { 1, 0, 0, 0, 2, 4, 0, 2 }, { 0, 0, 2, 0, 0, 1, 1, 0 }, { 1, 3, 4, 0, 0, 0, 1, 1 },
    { 0, 0, 0, 3, 0, 4, 2, 2 }, { 2, 3, 1, 0, 4, 2, 2, 0 }, { 0, 0, 2, 0, 2, 2, 4, 4 }, { 1, 2, 0, 2, 2, 0, 2, 4 },
};

static u8 ChampionshipForecastsMid[64][8] = {
    { 1, 0, 2, 4, 3, 0, 2, 0 }, { 0, 0, 1, 0, 3, 0, 0, 0 }, { 0, 3, 0, 2, 0, 1, 2, 0 }, { 1, 0, 3, 0, 0, 0, 0, 0 },
    { 0, 0, 0, 3, 0, 0, 2, 0 }, { 2, 1, 0, 0, 3, 0, 0, 0 }, { 0, 0, 1, 3, 0, 3, 0, 0 }, { 2, 1, 0, 0, 0, 0, 3, 0 },
    { 0, 0, 2, 0, 0, 2, 0, 0 }, { 1, 0, 0, 2, 0, 0, 0, 0 }, { 0, 2, 0, 0, 4, 0, 2, 0 }, { 1, 0, 0, 0, 0, 2, 0, 0 },
    { 1, 2, 0, 0, 2, 4, 0, 0 }, { 0, 0, 0, 2, 0, 0, 0, 0 }, { 0, 0, 2, 0, 0, 2, 0, 0 }, { 1, 2, 0, 1, 3, 0, 0, 0 },
    { 0, 0, 0, 0, 0, 0, 0, 0 }, { 1, 1, 2, 3, 0, 0, 4, 3 }, { 0, 0, 1, 2, 3, 4, 0, 2 }, { 3, 2, 0, 1, 2, 3, 0, 0 },
    { 1, 0, 4, 0, 1, 2, 3, 0 }, { 0, 0, 2, 4, 0, 0, 1, 2 }, { 2, 3, 3, 3, 3, 3, 3, 3 }, { 1, 3, 0, 3, 0, 3, 0, 3 },
    { 0, 0, 3, 0, 3, 0, 3, 0 }, { 0, 2, 2, 2, 2, 2, 2, 2 }, { 1, 2, 0, 2, 1, 4, 0, 2 }, { 0, 0, 2, 0, 2, 0, 2, 0 },
    { 0, 1, 4, 0, 0, 0, 0, 3 }, { 1, 2, 1, 2, 4, 0, 0, 0 }, { 1, 3, 2, 1, 0, 4, 0, 0 }, { 1, 0, 3, 2, 1, 0, 0, 0 },
    { 1, 0, 0, 3, 2, 1, 0, 0 }, { 0, 0, 2, 2, 3, 2, 1, 0 }, { 2, 0, 0, 3, 0, 3, 2, 1 }, { 0, 0, 2, 3, 3, 0, 0, 2 },
    { 0, 1, 0, 3, 0, 4, 2, 0 }, { 3, 0, 1, 0, 3, 2, 0, 0 }, { 0, 0, 0, 3, 0, 0, 0, 1 }, { 0, 2, 0, 2, 0, 3, 1, 0 },
    { 0, 0, 2, 0, 0, 1, 0, 0 }, { 2, 3, 2, 3, 1, 3, 2, 3 }, { 0, 1, 3, 2, 3, 1, 3, 2 }, { 0, 0, 1, 0, 2, 0, 1, 0 },
    { 2, 2, 0, 1, 0, 2, 0, 1 }, { 0, 0, 2, 0, 0, 3, 0, 3 }, { 0, 3, 0, 4, 0, 0, 3, 0 }, { 3, 0, 3, 0, 0, 3, 0, 0 },
    { 0, 2, 0, 4, 3, 0, 0, 1 }, { 2, 0, 0, 2, 2, 0, 4, 0 }, { 0, 3, 2, 0, 0, 2, 0, 0 }, { 3, 2, 0, 0, 0, 0, 2, 0 },
    { 2, 0, 0, 4, 0, 2, 0, 2 }, { 0, 3, 0, 4, 0, 4, 2, 1 }, { 0, 3, 3, 0, 2, 0, 1, 0 }, { 1, 0, 3, 3, 0, 0, 1, 1 },
    { 0, 2, 0, 3, 3, 0, 0, 0 }, { 2, 0, 0, 4, 3, 3, 1, 1 }, { 0, 0, 4, 2, 0, 3, 3, 0 }, { 3, 0, 0, 0, 0, 0, 3, 3 },
    { 0, 4, 0, 2, 3, 1, 2, 2 }, { 4, 0, 0, 3, 0, 2, 2, 0 }, { 0, 0, 3, 0, 2, 2, 1, 0 }, { 2, 3, 0, 2, 2, 0, 1, 0 },
};

static u8 ChampionshipForecastsHigh[64][8] = {
    { 0, 4, 2, 0, 4, 0, 2, 1 }, { 0, 0, 2, 4, 4, 3, 1, 2 }, { 0, 1, 3, 2, 3, 4, 4, 3 }, { 0, 0, 4, 0, 0, 0, 0, 4 },
    { 0, 2, 2, 4, 0, 0, 0, 0 }, { 0, 2, 3, 0, 4, 0, 1, 1 }, { 0, 2, 0, 4, 0, 4, 0, 2 }, { 0, 1, 0, 2, 0, 1, 4, 0 },
    { 0, 1, 2, 3, 4, 4, 4, 4 }, { 0, 0, 2, 3, 4, 1, 4, 3 }, { 0, 2, 3, 4, 2, 0, 3, 0 }, { 0, 1, 3, 4, 4, 3, 0, 1 },
    { 0, 1, 2, 4, 3, 0, 4, 2 }, { 0, 0, 2, 3, 3, 0, 3, 2 }, { 0, 1, 3, 2, 4, 4, 4, 0 }, { 0, 3, 3, 4, 4, 2, 2, 0 },
    { 0, 3, 0, 3, 0, 3, 0, 3 }, { 0, 1, 2, 3, 4, 0, 2, 4 }, { 0, 0, 1, 2, 3, 4, 0, 2 }, { 0, 0, 0, 1, 2, 3, 4, 1 },
    { 0, 2, 0, 0, 1, 2, 3, 4 }, { 0, 4, 2, 0, 3, 0, 1, 2 }, { 0, 4, 1, 4, 4, 3, 4, 4 }, { 0, 4, 0, 4, 0, 4, 2, 4 },
    { 0, 0, 4, 0, 4, 0, 4, 0 }, { 0, 3, 3, 3, 3, 3, 3, 3 }, { 0, 3, 0, 3, 0, 3, 2, 3 }, { 0, 0, 3, 0, 3, 0, 3, 4 },
    { 0, 1, 4, 2, 0, 3, 4, 3 }, { 0, 2, 1, 4, 0, 3, 2, 4 }, { 0, 3, 2, 1, 0, 2, 3, 0 }, { 0, 4, 3, 2, 1, 0, 3, 2 },
    { 4, 2, 4, 2, 4, 2, 4, 2 }, { 0, 0, 3, 4, 3, 2, 1, 0 }, { 2, 0, 4, 0, 4, 3, 2, 1 }, { 0, 2, 0, 4, 3, 0, 4, 2 },
    { 3, 1, 4, 3, 0, 0, 2, 0 }, { 0, 2, 1, 4, 3, 2, 0, 1 }, { 3, 0, 4, 3, 0, 2, 0, 1 }, { 0, 2, 0, 1, 0, 2, 3, 4 },
    { 2, 0, 2, 0, 3, 1, 0, 4 }, { 0, 3, 2, 3, 4, 3, 4, 3 }, { 1, 4, 3, 2, 3, 4, 3, 2 }, { 0, 0, 4, 0, 4, 0, 4, 0 },
    { 0, 4, 0, 1, 0, 4, 0, 1 }, { 1, 4, 2, 4, 2, 4, 2, 4 }, { 0, 4, 0, 4, 0, 4, 0, 4 }, { 0, 4, 3, 2, 1, 0, 4, 2 },
    { 0, 3, 3, 3, 3, 3, 3, 3 }, { 1, 2, 4, 4, 4, 3, 4, 4 }, { 0, 1, 3, 2, 4, 4, 4, 4 }, { 4, 3, 2, 1, 2, 2, 3, 4 },
    { 0, 4, 3, 2, 0, 1, 3, 4 }, { 0, 1, 2, 3, 4, 3, 2, 1 }, { 0, 4, 0, 4, 0, 4, 0, 4 }, { 0, 1, 0, 1, 0, 1, 0, 1 },
    { 2, 3, 4, 2, 3, 4, 2, 3 }, { 4, 3, 4, 3, 4, 3, 4, 3 }, { 3, 4, 3, 4, 3, 4, 3, 4 }, { 0, 0, 0, 0, 0, 0, 0, 0 },
    { 1, 1, 1, 1, 1, 1, 1, 1 }, { 2, 2, 2, 2, 2, 2, 2, 2 }, { 3, 3, 3, 3, 3, 3, 3, 3 }, { 4, 4, 4, 4, 4, 4, 4, 4 },
};

static u8 ChampionshipForecastsRandom[10][8] = {
    { 0, 4, 2, 0, 4, 0, 2, 1 }, { 0, 0, 2, 4, 4, 3, 1, 2 }, { 0, 1, 3, 2, 3, 4, 4, 3 }, { 0, 0, 4, 0, 0, 0, 0, 4 },
    { 0, 2, 2, 4, 0, 0, 0, 0 }, { 0, 2, 3, 0, 4, 0, 1, 1 }, { 0, 2, 0, 4, 0, 4, 0, 2 }, { 0, 1, 0, 2, 0, 1, 4, 0 },
    { 0, 1, 2, 3, 4, 4, 4, 4 }, { 0, 0, 2, 3, 4, 1, 4, 3 },
};
static s16 CourseFrameSlideX[20] = { 42, 43, 45, 48, 53, 60, 70, 83, 98, 118, 140, 160, 175, 188, 198, 205, 210, 213, 215, 216 };

// fabricated: "***** %s\n" sits here in .data with no code that reads it, the string of a function that the
// linker stripped (see "Stripped functions leave their strings" in docs/matching/data-and-sections.md).
static void StrippedPrintWeatherName(s32 weather) {
    OSReport("***** %s\n", WeatherDebugNames[weather]);
}
static s16 ExhibitionCourseIconX[1] = { 370 }; // .sdata
static s16 ChampionshipSubmenuDescriptors[4] = { 18, 26, 22, 19 }; // .sdata
static s16 StuntSubmenuDescriptors[3] = { 28, 24, 21 }; // .sdata
static s16 TimeAttackSubmenuDescriptors[3] = { 28, 24, 21 }; // .sdata
static s16 MultiplayerSubmenuDescriptors[4] = { 27, 23, 20, 32 }; // .sdata

// .bss, 0x8062D028-0x80631EA0: statics first, then the globals in order of first use.
static s8 CourseInMode[12];
static s8 CourseInDifficulty[12];
static s16 MenuFadeInPulsePeaked[12];
static f32 MenuFadeInPulseValues[27];
static GXTexObj lbl_8062D0C4;
static GXTexObj lbl_8062D0E4;
static s8 MultiplayerCustomColorIdx[4][8]; // [pad][character]
static s8 MultiplayerLooseTight[4][8]; // [pad][character]
static s8 MultiplayerAccelSpeed[4][8]; // [pad][character]
CourseSelectDifficultyState CourseSelectStates[3];
MenuItemAnim lbl_8062D1B8[7];
MenuItemAnim lbl_8062D27C[8];
MenuItemAnim lbl_8062D35C;
MenuItemAnim lbl_8062D378[4];
s8 MultiplayerCustomColorTaken[8][4]; // [character][custom color]
s16 MultiplayerCharSelectStatBarsShown[8][5]; // [character][stat bar]
JetSki JetSkisMenuSnapshot[4];
MenuItemAnim lbl_80631AC8[10];
MenuItemAnim lbl_80631BE0[10]; // TODO: layout unknown
MenuItemAnim lbl_80631CF8;
char CourseVariantUnlocked[10][21];
s16 ChampionshipCourseRank[10]; // by course: the 0-based place, -1 not raced, -2 retired, -3 retire status 4
s16 lbl_80631DFC[10];
s32 DirectionRepeatTimers[4][4]; // [pad][direction]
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
    MultiplayerCharSelectStatBarsShown[0][0] = 0;
    JetSkisMenuSnapshot[0].gravityY = 0.0f;
    lbl_80631AC8[0].state = 0;
    lbl_80631BE0[0].state = 0;
    lbl_80631CF8.state = 0;
    CourseVariantUnlocked[0][0] = 0;
    ChampionshipCourseRank[0] = 0;
    lbl_80631DFC[0] = 0;
    DirectionRepeatTimers[0][0] = 0;
    AudioSettingsSpeakerPulse[0] = 0.0f;
    lbl_80631E60.dummy[0] = 0;
}

// Draws the colored band at the top of the screen, colored by game mode; alpha is the low byte.
void DrawMenuHeaderRect(u32 alpha) {
    u32 color;

    if (CurrentMenu == 0) {
        if ((MainMenuSubmenuOpen == 1 && MainMenuSubmenuSlideX == 293) ||
            (MainMenuSubmenuOpen == 0 && MainMenuSubmenuSlideX > 0)) {
            switch (GameKind.kind) {
            case 4:
            case 5:
            case 6:
                color = alpha | 0x08137500;
                break;
            case 0:
                color = alpha | 0x08137500;
                break;
            case 1:
                color = alpha | 0x08620000;
                break;
            case 2:
                color = alpha | 0xC89F0000;
                break;
            case 3:
                color = alpha | 0x84090000;
                break;
            }
        } else {
            color = alpha | 0x08137500;
        }
    } else {
        switch (GameKind.kind) {
        case 4:
        case 5:
        case 6:
            color = alpha | 0x08137500;
            break;
        case 0:
            color = alpha | 0x00008800;
            break;
        case 1:
            color = alpha | 0x08620000;
            break;
        case 2:
            color = alpha | 0xC89F0000;
            break;
        case 3:
            color = alpha | 0x84090000;
            break;
        }
    }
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
    GXColor1u32(color);
    GXPosition2s16(640, 0);
    GXColor1u32(color);
    GXPosition2s16(640, 87);
    GXColor1u32(color);
    GXPosition2s16(0, 87);
    GXColor1u32(color);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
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

// Grows the selected item and shrinks the others; sfx (if >= 0) plays when an item becomes selected.
void MenuItemsHighlightUpdate(MenuItemAnim* items, s16 count, s16 selected, s32 sfx) {
    s32 i;
    f32 t;

    for (i = 0; i < count; i++) {
        switch (items[i].state) {
        case 0:
            if (i != selected) {
                items[i].state = 1;
                items[i].speed = 0.4f;
            }
            break;
        case 4:
            items[i].sfxPlayed = 0;
            items[i].progress += items[i].speed;
            items[i].progress = items[i].progress > 1.0f ? 1.0f : items[i].progress;
            if (1.0f == items[i].progress) {
                items[i].value = 0.75f;
                items[i].state = 2;
            } else {
                items[i].value = 0.75f * items[i].progress;
            }
            break;
        case 1:
            items[i].progress += items[i].speed;
            items[i].progress = items[i].progress > 1.0f ? 1.0f : items[i].progress;
            if (1.0f == items[i].progress) {
                items[i].value = 0.75f;
                items[i].state = 2;
            } else {
                items[i].value = 0.75f * items[i].progress;
            }
            break;
        case 2:
            if (i == selected) {
                items[i].state = 3;
                items[i].speed = 0.3f;
                items[i].shakeWaterPending = 1;
            }
            break;
        case 3:
            items[i].progress -= items[i].speed;
            items[i].progress = items[i].progress < 0.0f ? 0.0f : items[i].progress;
            if (0.0f == items[i].progress) {
                items[i].state = 0;
                items[i].value = 1.0f;
                if (sfx >= 0 && items[i].sfxPlayed == 0) {
                    PlaySfx(sfx, 127, 64);
                }
                items[i].sfxPlayed = 0;
            } else if (items[i].progress >= 0.2f) {
                t = 1.818f * (items[i].progress - 0.2f);
                items[i].value = 1.2f * (1.0f - t) + 0.75f * t;
            } else {
                t = 1.818f * (items[i].progress - 0.2f);
                items[i].value = (1.0f - t) + 1.2f * t;
            }
            break;
        }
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

void EnterInitialMenu(void) {
    int i;

    ScreenTransitionFlags = 0x80000001;
    MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuTransitionOpacityR.a = 255;
    MenuTransitionState = 0;
    MenuFadeInOutVar = 0;
    MenuArrowBlinkFadingOut = 1;
    MenuArrowBlinkAlpha = 255;
    MenuFadeInLastPulseIdx = 0;
    MenuFadeInDoneMaybe = 0;
    for (i = 0; i <= 10; i++) {
        MenuFadeInPulseValues[i] = 0.0f;
        MenuFadeInPulsePeaked[i] = 0;
    }
    CurrentMenu = 15;
    if (NextMenu < 0) {
        LoadMenuTPL2(&NextMenuSpritePtr, "MENUMODE.TPL");
        NextMenu = 0;
    } else {
        switch (NextMenu) {
        case 0:
            LoadMenuTPL2(&NextMenuSpritePtr, "MENUMODE.TPL");
            NextMenu = 0;
            break;
        case 1:
            LoadMenuTPL2(&NextMenuSpritePtr, "MENU1CHR.TPL");
            NextMenu = 1;
            break;
        case 3:
            LoadMenuTPL2(&NextMenuSpritePtr, "MENUMCHR.TPL");
            NextMenu = 3;
            break;
        case 4:
            LoadMenuTPL2(&NextMenuSpritePtr, "MENUCRS.TPL");
            NextMenu = 4;
            break;
        default:
            OSReport("%d is not an initial mode\n", NextMenu);
            break;
        }
    }
    switch (NextMenu) {
    case 0:
        GoToMainMenu();
        break;
    case 1:
        GoToCharacterSelectMenu();
        break;
    case 3:
        GoToMultiplayerCharacterSelectMenu();
        break;
    case 4:
        GoToCourseSelectMenu();
        break;
    }
    CurrentMenu = NextMenu;
    NextMenu = -1;
}

// Leaves the current menu for NextMenu; returns 1 if there is none.
s32 SwitchToNextMenu(void) {
    int i;

    MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuTransitionOpacityR.a = 255;
    if (WentForwardBackwardInMenus == 1) {
        if (lbl_8069170C != 0) {
            MenuTransitionState = 8;
        } else {
            MenuTransitionState = 0;
        }
    } else if (WentForwardBackwardInMenus == 2) {
        if (lbl_8069170C != 0) {
            MenuTransitionState = 8;
        } else {
            MenuTransitionState = 0;
        }
    } else {
        MenuTransitionState = 1;
    }
    MenuFadeInLastPulseIdx = 0;
    MenuArrowBlinkFadingOut = 1;
    MenuArrowBlinkAlpha = 255;
    MenuFadeInDoneMaybe = 0;
    for (i = 0; i <= 10; i++) {
        MenuFadeInPulseValues[i] = 0.0f;
        MenuFadeInPulsePeaked[i] = 0;
    }
    if (NextMenu < 0) {
        return 1;
    }
    ExitCurrentMenu();
    switch (NextMenu) {
    case 0:
        GoToMainMenu();
        break;
    case 1:
        GoToCharacterSelectMenu();
        break;
    case 2:
        GoToCharacterCustomizeMenu();
        break;
    case 3:
        GoToMultiplayerCharacterSelectMenu();
        break;
    case 6:
        GoToMultiplayerPlayerCountMenuMaybe();
        break;
    case 4:
        GoToCourseSelectMenu();
        break;
    case 9:
        GoToAudioSettingsMenu();
        break;
    case 10:
        GoToRecordsMenu();
        break;
    case 11:
        GoToOptionsMenu();
        break;
    case 12:
        GoToMemoryCardMenu();
        break;
    case 13:
        GoToRumbleFeatureMenu();
        break;
    case 14:
        GoToPasswordMenu();
        break;
    }
    CurrentMenu = NextMenu;
    NextMenu = -1;
    return 0;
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

// TODO: the original loads the paths with lwzx (ours: add, lwz 0x0) and one register differs at the top.
// In refs/mwcc Operands_Add, lwzx needs the row address as a plain register, but ours is reg+0.
// Tried: a char** row local (copy-propagated away), the definition's [10][15] shape, other element types,
// one return at the end, rewrite_search.
char* GetCourseMovieFilePath(void) {
    s16 course;
    s16 weather;
    s16 difficulty;

    course = CourseMenuOrder[CourseSelectStates[GameKind.difficulty].courseSelection];
    if (IsExhibition) {
        return "Movies/dolphin.mvm";
    }
    if (course == 3 && lbl_80632A70[course][WeatherOrRaceIndex] == 19) {
        return "Movies/mfnight.mvm";
    }
    if (GameKind.kind == 4) {
        weather = lbl_802C9FC4[course][20].weatherType;
        difficulty = GameKind.difficulty;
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
        weather = lbl_802C9FC4[course][lbl_802CD2A0[course][GameKind.difficulty]].weatherType;
        return MovieFilePathList[course][weather][GameKind.difficulty];
    }
    return MovieFilePathList[course][lbl_80690AA8[WeatherOrRaceIndex]][GameKind.difficulty];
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

// Draws the copy of the frame buffer through the mask texture, faded by MenuTransitionOpacityR.
void DrawMaskedFrameBufCopy(s32 x, s32 y) {
    GXColor color;
    s16 w = 389;
    s16 h = 279;

    Setup2DRenderState();
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
    GXSetNumChans(1);
    GXSetNumTexGens(2);
    GXSetNumTevStages(2);
    color = MenuTransitionOpacityR;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_TEXC, GX_CC_C0, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_TEXA, GX_CA_APREV, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXLoadTexObj(&lbl_8062D0C4, GX_TEXMAP0);
    GXLoadTexObj(&lbl_8062D0E4, GX_TEXMAP1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 14);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(x, y);
    GXTexCoord2f32(0.0f, 0.0f);
    GXTexCoord2f32(0.0f, 0.0f);
    GXPosition2s16(x, y + h);
    GXTexCoord2f32(0.0f, 1.0f);
    GXTexCoord2f32(0.0f, 1.0f);
    GXPosition2s16(x + w, y + h);
    GXTexCoord2f32(1.0f, 1.0f);
    GXTexCoord2f32(1.0f, 1.0f);
    GXPosition2s16(x + w, y);
    GXTexCoord2f32(1.0f, 0.0f);
    GXTexCoord2f32(1.0f, 0.0f);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// Like FormatAndDrawRaceTime in wrResult.c, but only the maximum time is drawn as dashes.
void DrawRaceTime(s16 x, s16 y, s32 timeMs, u32 rgba, s32 scaled) {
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
    if (timeMs == 599999) {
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
    if (scaled != 0) {
        DrawTextScaled(0.75f, x, y, rgba, str);
    } else {
        DrawText(x, y, rgba, str);
    }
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

// TODO: the original loads CourseInDifficulty[course] before the champCourseRaced test (lbz 0xc off CourseInMode).
// Tried: an s8 local or a pointer for it (worse), s32 course, rewrite_search (nothing).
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

// Marks which courses the selected mode and difficulty offer, then moves the course selection to an offered one.
// Returns 0 (and keeps the selection) when there is none.
s32 InitCourseSelectAvailability(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 prev = state->courseSelection;
    int i;

    for (i = 0; i < 10; i++) {
        CourseInMode[i] = 1;
        CourseInDifficulty[i] = 1;
    }
    if (GameKind.kind == 0 && IsExhibition == 0) {
        CourseInMode[0] = 0;
    }
    if (GameKind.kind == 1 || GameKind.kind == 2 || (GameKind.kind == 3 && GameKind.unk10 == 0)) {
        CourseInMode[0] = 0;
    }
    CourseInMode[9] = 0;
    CourseInMode[5] = 0;
    if (GameKind.kind == 0) {
        if (IsExhibition == 1) {
            NumCoursesForMode = 1;
            for (i = 1; i < 10; i++) {
                CourseInMode[i] = 0;
            }
        } else {
            switch (GameKind.difficulty) {
            case 0:
                CourseInMode[6] = 0;
                CourseInMode[3] = 0;
                if (WeatherOrRaceIndex <= 3) {
                    CourseInDifficulty[8] = 0;
                }
                NumCoursesForMode = 5;
                break;
            case 1:
                CourseInMode[3] = 0;
                if (WeatherOrRaceIndex <= 4) {
                    CourseInDifficulty[6] = 0;
                }
                NumCoursesForMode = 6;
                break;
            case 2:
                if (WeatherOrRaceIndex <= 5) {
                    CourseInDifficulty[3] = 0;
                }
                NumCoursesForMode = 7;
                break;
            }
        }
    } else if (GameKind.kind == 4 || (GameKind.kind == 3 && GameKind.unk10 == 1)) {
        NumCoursesForMode = 8;
        CourseInDifficulty[8] = NormalChampionshipCleared[0];
        CourseInDifficulty[6] = NormalChampionshipCleared[1];
        CourseInDifficulty[3] = NormalChampionshipCleared[2];
    } else {
        switch (GameKind.difficulty) {
        case 0:
            CourseInMode[6] = 0;
            CourseInMode[3] = 0;
            if (GameKind.kind == 1 || GameKind.kind == 2 || (GameKind.kind == 3 && GameKind.unk10 == 0)) {
                NumCoursesForMode = 5;
            } else {
                NumCoursesForMode = 6;
            }
            CourseInDifficulty[8] = NormalChampionshipCleared[0];
            CourseInDifficulty[6] = NormalChampionshipCleared[1];
            CourseInDifficulty[3] = NormalChampionshipCleared[2];
            break;
        case 1:
            CourseInMode[3] = 0;
            if (GameKind.kind == 1 || GameKind.kind == 2 || GameKind.kind == 3) {
                NumCoursesForMode = 6;
            } else {
                NumCoursesForMode = 7;
            }
            CourseInDifficulty[6] = NormalChampionshipCleared[1];
            CourseInDifficulty[3] = NormalChampionshipCleared[2];
            break;
        case 2:
            if (GameKind.kind == 1 || GameKind.kind == 2 || GameKind.kind == 3) {
                NumCoursesForMode = 7;
            } else {
                NumCoursesForMode = 8;
            }
            CourseInDifficulty[3] = NormalChampionshipCleared[2];
            break;
        }
    }
    for (i = 0; ; i++) {
        if (state->champCourseRaced[CourseMenuOrder[state->courseSelection]] == 0 || GameKind.kind != 0) {
            if (CourseInMode[CourseMenuOrder[state->courseSelection]] == 1 &&
                CourseInDifficulty[CourseMenuOrder[state->courseSelection]] == 1) {
                return 1;
            }
        }
        state->courseSelection++;
        if (i > 10) {
            state->courseSelection = prev;
            return 0;
        }
        if (state->courseSelection < 0) {
            state->courseSelection = 9;
        } else if (state->courseSelection > 9) {
            state->courseSelection = 0;
        }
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
            MultiplayerCustomColorIdx[i][j] = 0;
            MultiplayerLooseTight[i][j] = 5;
            MultiplayerAccelSpeed[i][j] = 5;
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

// Sets up the submenu of the selected game mode: its items, which of them are enabled, and the selection.
// lbl_80691716 is the number of items.
void ConfigureGameModeMenu(void) {
    OSCheckHeap(MainHeap);
    MainMenuSubmenuFadeAlpha = 0;
    MainMenuSubmenuItemEnabled[0] = 0;
    MainMenuSubmenuItemEnabled[1] = 0;
    MainMenuSubmenuItemEnabled[2] = 0;
    MainMenuSubmenuItemEnabled[3] = 0;
    MainMenuSubmenuItemEnabled[4] = 0;
    MainMenuSubmenuItemEnabled[5] = 0;
    MainMenuSubmenuItemEnabled[6] = 0;
    MainMenuSubmenuItemEnabled[7] = 0;
    switch (GameKind.kind) {
    case 0:
        GameKind.numPlayers = 1;
        GameKind.numCharacters = 8;
        lbl_80691716 = 4;
        if (DolphinParkCleared == 0) {
            MainMenuSubmenuItemEnabled[0] = 1;
            SubmenuSelection = 0;
        } else {
            SubmenuSelection = LastSubmenuSelectionPerGameKind[0];
            if (ChampionshipPodiumFinishes[1] != 0) {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
                MainMenuSubmenuItemEnabled[2] = 1;
                MainMenuSubmenuItemEnabled[3] = 1;
            } else if (ChampionshipPodiumFinishes[0] != 0) {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
                MainMenuSubmenuItemEnabled[2] = 1;
            } else {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
            }
        }
        break;
    case 2:
        GameKind.numPlayers = 1;
        GameKind.numCharacters = 1;
        lbl_80691716 = 3;
        if (DolphinParkCleared == 0) {
            MainMenuSubmenuItemEnabled[0] = 1;
            SubmenuSelection = 0;
        } else {
            SubmenuSelection = LastSubmenuSelectionPerGameKind[2];
            if (ChampionshipPodiumFinishes[1] != 0) {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
                MainMenuSubmenuItemEnabled[2] = 1;
            } else if (ChampionshipPodiumFinishes[0] != 0) {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
            } else {
                MainMenuSubmenuItemEnabled[0] = 1;
            }
        }
        break;
    case 1:
        GameKind.numPlayers = 1;
        GameKind.numCharacters = 1;
        lbl_80691716 = 3;
        if (DolphinParkCleared == 0) {
            MainMenuSubmenuItemEnabled[0] = 1;
            SubmenuSelection = 0;
        } else {
            SubmenuSelection = LastSubmenuSelectionPerGameKind[1];
            if (ChampionshipPodiumFinishes[1] != 0) {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
                MainMenuSubmenuItemEnabled[2] = 1;
            } else if (ChampionshipPodiumFinishes[0] != 0) {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
            } else {
                MainMenuSubmenuItemEnabled[0] = 1;
            }
        }
        break;
    case 3:
        lbl_80691716 = 4;
        if (DolphinParkCleared == 0) {
            MainMenuSubmenuItemEnabled[0] = 1;
            MainMenuSubmenuItemEnabled[3] = 1;
            SubmenuSelection = 0;
        } else {
            SubmenuSelection = LastSubmenuSelectionPerGameKind[3];
            MainMenuSubmenuItemEnabled[3] = 1;
            if (ChampionshipPodiumFinishes[1] != 0) {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
                MainMenuSubmenuItemEnabled[2] = 1;
            } else if (ChampionshipPodiumFinishes[0] != 0) {
                MainMenuSubmenuItemEnabled[0] = 1;
                MainMenuSubmenuItemEnabled[1] = 1;
            } else {
                MainMenuSubmenuItemEnabled[0] = 1;
            }
        }
        break;
    case 4:
        GameKind.numPlayers = 1;
        GameKind.numCharacters = 1;
        SubmenuSelection = 0;
        break;
    case 5:
        GameKind.numPlayers = 1;
        GameKind.numCharacters = 1;
        lbl_80691716 = 2;
        MainMenuSubmenuItemEnabled[0] = 1;
        MainMenuSubmenuItemEnabled[1] = 1;
        SubmenuSelection = 0;
        break;
    case 6:
        if (PasswordOptionUnlocked == 1) {
            lbl_80691716 = 6;
            MainMenuSubmenuItemEnabled[0] = 1;
            MainMenuSubmenuItemEnabled[1] = 1;
            MainMenuSubmenuItemEnabled[2] = 1;
            MainMenuSubmenuItemEnabled[3] = 1;
            MainMenuSubmenuItemEnabled[4] = 1;
            MainMenuSubmenuItemEnabled[5] = 1;
        } else {
            lbl_80691716 = 5;
            MainMenuSubmenuItemEnabled[0] = 1;
            MainMenuSubmenuItemEnabled[1] = 1;
            MainMenuSubmenuItemEnabled[2] = 1;
            MainMenuSubmenuItemEnabled[3] = 1;
            MainMenuSubmenuItemEnabled[4] = 1;
        }
        SubmenuSelection = 0;
        break;
    }
    MenuFadeInOutVar = 255;
    SavedGameStateTimer = GameStateTimer;
}

// The list of game modes. After 30 seconds without input it goes back to the attract movie.
void MainMenuGameModeSelectUpdate(void) {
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
        switch (GameKind.kind) {
        case 4:
            NextMenu = 1;
            GameKind.numPlayers = 1;
            GameKind.numCharacters = 1;
            break;
        case 5:
            NextMenu = 1;
            GameKind.course = 0;
            GameKind.numPlayers = 1;
            GameKind.numCharacters = 1;
            break;
        }
    } else {
        MenuArrowBlinkUpdate();
        if (GameStateTimer - SavedGameStateTimer >= 30.0f) {
            ScreenTransitionFlags = 0xC0000000;
            lbl_80690FF0 = 0;
            MenuTransitionState = 7;
            GameKind.kind = 0;
        }
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && MainMenuSubmenuSlideX == 0) {
            MenuArrowBlinkAlpha = 235;
            MenuArrowBlinkFadingOut = 0;
            MenuArrowTransparencyVal = 0.0f;
            ConfigureGameModeMenu();
            if (GameKind.kind == 3) {
                if (NumPads >= 2) {
                    PlaySfx(0x18, 0x7F, 0x40);
                    MainMenuSubmenuOpen = 1;
                } else {
                    PlaySfx(0x23, 0x7F, 0x40);
                }
            } else if (GameKind.kind == 5) {
                PlaySfx(0xD6, 0x7F, 0x40);
                lbl_8069173C = 1;
                MenuTransitionState = 2;
                LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            } else if (GameKind.kind == 6) {
                PlaySfx(0x18, 0x7F, 0x40);
                MainMenuSubmenuOpen = 1;
            } else if (GameKind.kind == 4) {
                PlaySfx(0xD6, 0x7F, 0x40);
                lbl_8069173C = 1;
                MenuTransitionState = 2;
                LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            } else {
                PlaySfx(0x18, 0x7F, 0x40);
                MainMenuSubmenuOpen = 1;
            }
            MenuItemsHighlightInit(lbl_8062D1B8, 7, GameKind.kind);
            return;
        }
        if (MainMenuSubmenuSlideX == 0 && MainMenuSubmenuOpen == 0 &&
            (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP))) {
            SavedGameStateTimer = GameStateTimer;
            lbl_8069171E = 1;
            if (ButtonDownBitfield[0] & PAD_BUTTON_DOWN) {
                if (++GameKind.kind >= 7) {
                    GameKind.kind = 0;
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_UP) {
                if (--GameKind.kind < 0) {
                    GameKind.kind = 6;
                }
            }
        }
        MenuItemsHighlightUpdate(lbl_8062D1B8, 7, GameKind.kind, 0x1A);
        ResetControllerAssignments();
    }
}

// Applies the selected submenu item: the difficulty or the next menu's TPL.
void MainMenuApplySubmenuSelection(void) {
    switch (GameKind.kind) {
    case 0:
        LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
        if (DolphinParkCleared == 0) {
            GameKind.difficulty = 0;
            IsExhibition = 1;
        } else if (SubmenuSelection == 0) {
            IsExhibition = 1;
            GameKind.difficulty = 0;
        } else {
            IsExhibition = 0;
            GameKind.difficulty = SubmenuSelection - 1;
        }
        ResetChampionshipProgress();
        PickChampionshipWeatherForecast();
        PickWeatherVariantPerCourse();
        break;
    case 2:
        LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
        if (DolphinParkCleared == 0) {
            GameKind.difficulty = 0;
        } else {
            GameKind.difficulty = SubmenuSelection;
        }
        break;
    case 1:
        LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
        if (DolphinParkCleared == 0) {
            GameKind.difficulty = 0;
        } else {
            GameKind.difficulty = SubmenuSelection;
        }
        WeatherOrRaceIndex = 0;
        lbl_80690AA8 = lbl_80690A08;
        PickWeatherVariantPerCourse();
        break;
    case 3:
        LoadMenuTPL(&NextMenuSpritePtr, "MENUMCHR.TPL");
        GameKind.unk10 = 0;
        GameKind.numPlayers = NumPads;
        if (DolphinParkCleared == 0) {
            GameKind.difficulty = 0;
            if (SubmenuSelection == 3) {
                GameKind.difficulty = 0;
                GameKind.unk10 = 1;
            } else {
                GameKind.difficulty = SubmenuSelection;
            }
        } else if (SubmenuSelection == 3) {
            GameKind.difficulty = 0;
            GameKind.unk10 = 1;
        } else {
            GameKind.difficulty = SubmenuSelection;
        }
        lbl_80690AA8 = lbl_80690A08;
        PickWeatherVariantPerCourse();
        break;
    case 4:
        break;
    case 5:
        LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
        GameKind.course = 0;
        break;
    case 6:
        if (PasswordOptionUnlocked == 1) {
            switch (SubmenuSelection) {
            case 2:
                LoadMenuTPL(&NextMenuSpritePtr, "MENUAUD.TPL");
                break;
            case 1:
                LoadMenuTPL(&NextMenuSpritePtr, "MENUREC.TPL");
                break;
            case 3:
                LoadCardMenuPopupTPL();
                break;
            case 4:
                LoadMenuTPL(&NextMenuSpritePtr, "MENURUMB.TPL");
                break;
            case 5:
                break;
            }
        } else {
            switch (SubmenuSelection) {
            case 1:
                LoadMenuTPL(&NextMenuSpritePtr, "MENUAUD.TPL");
                break;
            case 0:
                LoadMenuTPL(&NextMenuSpritePtr, "MENUREC.TPL");
                break;
            case 2:
                LoadCardMenuPopupTPL();
                break;
            case 3:
                LoadMenuTPL(&NextMenuSpritePtr, "MENURUMB.TPL");
                break;
            case 4:
                break;
            }
        }
        break;
    }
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

// The submenu of a game mode. Start, X and Z held together on the options submenu unlock the password item.
void MainMenuSubmenuUpdate(void) {
    if (MenuTransitionState == 4) {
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
        switch (GameKind.kind) {
        case 0:
        case 1:
        case 2:
        case 4:
        case 5:
            NextMenu = 1;
            break;
        case 3:
            NextMenu = 3;
            break;
        case 6:
            if (PasswordOptionUnlocked == 1) {
                switch (SubmenuSelection) {
                case 2:
                    NextMenu = 9;
                    break;
                case 1:
                    NextMenu = 10;
                    break;
                case 5:
                    ScreenTransitionFlags = 0xC0000000;
                    lbl_80690FF0 = 11;
                    MenuTransitionState = 7;
                    NextMenu = -1;
                    FadeOutMusic(15);
                    break;
                case 3:
                    NextMenu = 12;
                    break;
                case 4:
                    NextMenu = 13;
                    break;
                case 0:
                    NextMenu = 14;
                    break;
                }
            } else {
                switch (SubmenuSelection) {
                case 1:
                    NextMenu = 9;
                    break;
                case 0:
                    NextMenu = 10;
                    break;
                case 4:
                    ScreenTransitionFlags = 0xC0000000;
                    lbl_80690FF0 = 11;
                    MenuTransitionState = 7;
                    NextMenu = -1;
                    FadeOutMusic(15);
                    break;
                case 2:
                    NextMenu = 12;
                    break;
                case 3:
                    NextMenu = 13;
                    break;
                }
            }
            break;
        }
    } else {
        MenuArrowBlinkUpdate();
        if (MainMenuSubmenuSlideX == 293) {
            MainMenuSubmenuFadeAlpha += 20;
            MainMenuSubmenuFadeAlpha = MainMenuSubmenuFadeAlpha > 255 ? 255 : MainMenuSubmenuFadeAlpha;
        }
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && MainMenuSubmenuSlideX == 293) {
            PlaySfx(0xD6, 0x7F, 0x40);
            lbl_8069173C = 1;
            MenuTransitionState = 2;
            MainMenuApplySubmenuSelection();
            return;
        }
        if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && MainMenuSubmenuSlideX == 293) {
            PlaySfx(0x17, 0x7F, 0x40);
            MainMenuSubmenuOpen = 0;
            MenuItemsHighlightInit(lbl_8062D1B8, 7, GameKind.kind);
            SavedGameStateTimer = GameStateTimer;
            return;
        }
        if (PasswordOptionUnlocked == 0 && (ButtonPressedBitfield[0] & PAD_BUTTON_START) &&
            (ButtonPressedBitfield[0] & PAD_BUTTON_X) && (ButtonPressedBitfield[0] & PAD_TRIGGER_Z) &&
            GameKind.kind == 6 && MainMenuSubmenuSlideX == 293) {
            PlaySfx(0xCC, 0x7F, 0x40);
            lbl_80691716 = 6;
            MainMenuSubmenuItemEnabled[0] = 1;
            MainMenuSubmenuItemEnabled[1] = 1;
            MainMenuSubmenuItemEnabled[2] = 1;
            MainMenuSubmenuItemEnabled[3] = 1;
            MainMenuSubmenuItemEnabled[4] = 1;
            MainMenuSubmenuItemEnabled[5] = 1;
            PasswordOptionUnlocked = 1;
            SubmenuSelection = 0;
            return;
        }
        SavedGameStateTimer = GameStateTimer;
        if (MainMenuSubmenuSlideX == 293 && (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP))) {
            SavedGameStateTimer = GameStateTimer;
            if (ButtonDownBitfield[0] & PAD_BUTTON_DOWN) {
                MainMenuMoveSubmenuSelection(1);
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_UP) {
                MainMenuMoveSubmenuSelection(-1);
            }
        }
        MenuItemsHighlightUpdate(lbl_8062D1B8, 7, GameKind.kind, 0x1A);
    }
}

// The game mode list: the items that aren't selected first, faded, then the selected one, which slides left when
// its submenu opens.
static s16 MainMenuModeIconDescriptors[7] = { 2, 7, 6, 4, 3, 8, 5 };
static s16 MainMenuModeNameDescriptors[7] = { 9, 14, 13, 11, 10, 15, 12 };
static s16 MainMenuModeIconY[7] = { 87, 140, 193, 246, 302, 342, 382 };
static s16 MainMenuModeNameY[7] = { 104, 157, 210, 263, 320, 360, 400 };
static s16 OptionsSubmenuDescriptorsPassword[6] = { 29, 30, 16, 25, 31, 17 };
static s16 OptionsSubmenuDescriptors[5] = { 30, 16, 25, 31, 17 };

void MainMenuGameModeListDraw(void) {
    int i;

    CurrentMenuSpritePtr->alpha = 120;
    for (i = 0; i < 7; i++) {
        if (lbl_8062D1B8[i].state != 0) {
            CurrentMenuSpritePtr->descriptor = MainMenuModeIconDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 303, MainMenuModeIconY[i], lbl_8062D1B8[i].progress,
                                    0.9f * lbl_8062D1B8[i].value);
            CurrentMenuSpritePtr->descriptor = MainMenuModeNameDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 353, MainMenuModeNameY[i], lbl_8062D1B8[i].progress,
                                    lbl_8062D1B8[i].value);
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    for (i = 0; i < 7; i++) {
        if (lbl_8062D1B8[i].state == 0) {
            CurrentMenuSpritePtr->descriptor = MainMenuModeIconDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 303 - MainMenuSubmenuSlideX, MainMenuModeIconY[i],
                                    lbl_8062D1B8[i].progress, lbl_8062D1B8[i].value);
            CurrentMenuSpritePtr->descriptor = MainMenuModeNameDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 375 - MainMenuSubmenuSlideX, MainMenuModeNameY[i],
                                    lbl_8062D1B8[i].progress, lbl_8062D1B8[i].value);
            if (lbl_8062D1B8[i].shakeWaterPending != 0) {
                if (i < 5) {
                    ShakeWaveBGWater(336, MainMenuModeIconY[i] + 33, 33, 100);
                } else {
                    ShakeWaveBGWater(336, MainMenuModeIconY[i] + 33, 22, 100);
                }
                lbl_8062D1B8[i].shakeWaterPending = 0;
                WaveBG_AddRippleRect(383, MainMenuModeIconY[i] + 32, 250, 15, 100);
            }
            if (MainMenuSubmenuSlideX > 0 && MainMenuSubmenuSlideX < 293) {
                if (i < 5) {
                    ShakeWaveBGWater(336 - MainMenuSubmenuSlideX, MainMenuModeIconY[i] + 33, 33, 100);
                } else {
                    ShakeWaveBGWater(336 - MainMenuSubmenuSlideX, MainMenuModeIconY[i] + 33, 22, 100);
                }
            }
        }
    }
}

// TODO: frame-only, 0x10 bytes short.
// The items of the open submenu, below the game mode's icon: gray when locked, pulsing when selected.
// The time attack submenu shows the ghost icon next to the difficulty of the loaded ghost.
void MainMenuSubmenuDraw(void) {
    s32 i;
    s32 y;

    switch (GameKind.kind) {
    case 0:
        y = MainMenuModeIconY[0] + 60;
        for (i = 0; i < 4; i++, y += 30) {
            if (MainMenuSubmenuItemEnabled[i] == 0) {
                CurrentMenuSpritePtr->color1 = 0x808080FF;
            } else if (SubmenuSelection == i) {
                CurrentMenuSpritePtr->color1 =
                    ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                    ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                    ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            CurrentMenuSpritePtr->descriptor = ChampionshipSubmenuDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, 82, y);
        }
        break;
    case 2:
        y = MainMenuModeIconY[2] + 60;
        for (i = 0; i < 3; i++, y += 30) {
            if (MainMenuSubmenuItemEnabled[i] == 0) {
                CurrentMenuSpritePtr->color1 = 0x808080FF;
            } else if (SubmenuSelection == i) {
                CurrentMenuSpritePtr->color1 =
                    ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                    ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                    ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            CurrentMenuSpritePtr->descriptor = StuntSubmenuDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, 82, y);
        }
        break;
    case 1:
        y = MainMenuModeIconY[1] + 60;
        for (i = 0; i < 3; i++, y += 30) {
            if (MainMenuSubmenuItemEnabled[i] == 0) {
                CurrentMenuSpritePtr->color1 = 0x808080FF;
            } else if (SubmenuSelection == i) {
                CurrentMenuSpritePtr->color1 =
                    ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                    ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                    ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            CurrentMenuSpritePtr->descriptor = TimeAttackSubmenuDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, 82, y);
            if (LoadedGhostDifficulty == i) {
                s16 ghostX[3] = { 166, 139, 162 };
                s16 ghostY[3] = { 206, 236, 266 };

                CurrentMenuSpritePtr->descriptor = 1;
                DrawSpriteUntinted(CurrentMenuSpritePtr, ghostX[i], ghostY[i] + GhostIconBobOffsets[GhostIconBobFrame]);
                if (MenuTransitionState != 1) {
                    GhostIconBobFrame = 1;
                } else if (GameStateFrameCounter & 1) {
                    GhostIconBobFrame++;
                    GhostIconBobFrame = GhostIconBobFrame >= 8 ? 0 : GhostIconBobFrame;
                }
            }
        }
        break;
    case 3:
        y = MainMenuModeIconY[3] + 60;
        for (i = 0; i < 4; i++, y += 30) {
            if (MainMenuSubmenuItemEnabled[i] == 0) {
                CurrentMenuSpritePtr->color1 = 0x808080FF;
            } else if (SubmenuSelection == i) {
                CurrentMenuSpritePtr->color1 =
                    ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                    ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                    ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            CurrentMenuSpritePtr->descriptor = MultiplayerSubmenuDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, 82, y);
        }
        break;
    case 6:
        y = MainMenuModeIconY[6] - (lbl_80691716 - 1) * 30 - 15;
        if (PasswordOptionUnlocked == 1) {
            for (i = 0; i < 6; i++, y += 30) {
                if (MainMenuSubmenuItemEnabled[i] == 0) {
                    CurrentMenuSpritePtr->color1 = 0x808080FF;
                } else if (SubmenuSelection == i) {
                    CurrentMenuSpritePtr->color1 =
                        ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                        ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                        ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
                } else {
                    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                }
                CurrentMenuSpritePtr->descriptor = OptionsSubmenuDescriptorsPassword[i];
                DrawSpriteTinted(CurrentMenuSpritePtr, 82, y);
            }
        } else {
            for (i = 0; i < 5; i++, y += 30) {
                if (MainMenuSubmenuItemEnabled[i] == 0) {
                    CurrentMenuSpritePtr->color1 = 0x808080FF;
                } else if (SubmenuSelection == i) {
                    CurrentMenuSpritePtr->color1 =
                        ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                        ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                        ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
                } else {
                    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                }
                CurrentMenuSpritePtr->descriptor = OptionsSubmenuDescriptors[i];
                DrawSpriteTinted(CurrentMenuSpritePtr, 82, y);
            }
        }
        break;
    }
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes.
void MainMenuDraw(void) {
    s32 savedFadeAlpha;
    PAD_STACK(4);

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

// fabricated
static inline void ResetTopSpeedPoints(void) {
    s32 i;

    for (i = 0; i < 5; i++) {
        SmthTopSpeedPoints[i] = 0;
    }
}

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
    ResetTopSpeedPoints();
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

// TODO: one line: the original converts the voice to u16 again before PlaySfx (u32/s32 voice did not give it).
// `s32 voice = (u16)...unk14` gives both clrlwi but in r0 with an `mr r3, r0` (2 lines); a static u16 helper for
// the clamp and lookup changes the code (43+).
// The single player character select. A picks the character (and goes on to the course select, or straight to
// the race), Z opens the customize screen, B goes back. The selected character's music and movie start after a
// moment on the same character.
#include "wrMainMenuData2.h"

void CharacterSelectUpdate(void) {
    s32 music;
    s32 character;
    u16 voice;

    THPMovieUpdate();
    if (MenuTransitionState == 0) {
        SavedGameStateTimer = GameStateTimer;
        if (InCharacterCustomizeScreen == 0) {
            MenuFadeInUpdate();
            MenuJetSkiAlpha = MenuFadeInOutVar;
        } else {
            CharToCourseTransitionVal += 1.0f;
            if (CharToCourseTransitionVal > 80.0f) {
                MenuFadeInOutVar = 255.0f * (CharToCourseTransitionVal - 80.0f) / 10.0f;
            } else {
                MenuFadeInOutVar = 0;
            }
            if (CharToCourseTransitionVal >= 90.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
                MenuTransitionState = 1;
                InCharacterCustomizeScreen = 0;
            }
            MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
            MenuArrowTransparencyVal = 0.0f;
            MenuItemsTransitionInUpdateMaybe(lbl_8062D27C, 8, lbl_806917A6);
            MenuJetSkiAlpha = 255;
        }
    } else if (MenuTransitionState == 4) {
        if (InCharacterCustomizeScreen != 0) {
            CharToCourseTransitionVal += 1.0f;
            if (CharToCourseTransitionVal <= 60.0f) {
                MenuFadeInOutVar = 255.0f * (1.0f - CharToCourseTransitionVal / 60.0f);
            } else {
                MenuFadeInOutVar = 0;
            }
            if (CharToCourseTransitionVal >= 70.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
                if (WentForwardBackwardInMenus == 1) {
                    MenuTransitionState = 10;
                } else {
                    MenuTransitionState = 11;
                }
            }
            MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
            MenuArrowTransparencyVal = 0.0f;
            MenuItemsTransitionOutUpdateMaybe(lbl_8062D27C, 8, lbl_806917A6);
        } else {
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
            MenuJetSkiAlpha = MenuFadeInOutVar;
        }
    } else if (MenuTransitionState == 8) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal > 80.0f) {
            MenuFadeInOutVar = 255.0f * (CharToCourseTransitionVal - 80.0f) / 10.0f;
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 90.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            MenuTransitionState = 1;
            InCharacterCustomizeScreen = 0;
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionInUpdateMaybe(lbl_8062D27C, 8, lbl_806917A6);
        MenuJetSkiAlpha = MenuFadeInOutVar;
        SavedGameStateTimer = GameStateTimer;
    } else if (MenuTransitionState == 9) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal <= 60.0f) {
            MenuFadeInOutVar = 255.0f * (1.0f - CharToCourseTransitionVal / 60.0f);
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 70.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            if (WentForwardBackwardInMenus == 1) {
                MenuTransitionState = 10;
            } else {
                MenuTransitionState = 11;
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionOutUpdateMaybe(lbl_8062D27C, 8, lbl_806917A6);
        if (InCharacterCustomizeScreen == 0) {
            MenuJetSkiAlpha = MenuFadeInOutVar;
        }
    } else if (MenuTransitionState == 2) {
        lbl_8069173C = lbl_8069173C > 0 ? lbl_8069173C - 1 : 0;
        MenuMovieFadeUpdate();
        if ((lbl_8069173C == 0 && (MenuMovieState == 9 || MenuMovieState == 0) && lbl_80691DBE != 0) ||
            InCharacterCustomizeScreen != 0) {
            if (GameKind.kind == 3 || GameKind.kind == 5 || lbl_80691812 != 0) {
                WentForwardBackwardInMenus = 1;
                MenuTransitionState = 4;
                lbl_8069170C = 0;
            } else {
                WentForwardBackwardInMenus = 1;
                MenuTransitionState = 9;
                CharToCourseTransitionVal = 0.0f;
                lbl_80691708 = 0;
                lbl_8069170A = 1;
                lbl_8069170C = InCharacterCustomizeScreen == 1 ? 0 : 1;
            }
        }
    } else if (MenuTransitionState == 5 || MenuTransitionState == 10) {
        if (InCharacterCustomizeScreen == 0 && GameKind.kind == 5) {
            JetSkis[0].committedCharacter = JetSkis[0].character;
            AssignCpuCharacters(1);
            NextMenu = -1;
            ScreenTransitionFlags = 0xC0000000;
            lbl_80690FF0 = GameKind.kind == 5 ? 14 : 5;
            FadeOutMusic(15);
            MenuTransitionState = 7;
        } else if (InCharacterCustomizeScreen == 0 && lbl_80691812 != 0) {
            JetSkis[0].committedCharacter = JetSkis[0].character;
            AssignCpuCharacters(1);
            NextMenu = -1;
            NextGameState = 9;
        } else {
            music = JetSkis[0].character + 16;
            if (SoundTestCheatEnabled != 0 && JetSkis[0].character == SoundTestCheatCharacter) {
                music = 15;
            }
            if (music != GetPlayingMusicFileIdx()) {
                FadeOutMusic(10);
            }
            PlayMusicStream(music, -1, 0, 1);
            JetSkis[0].committedCharacter = JetSkis[0].character;
            AssignCpuCharacters(1);
            if (InCharacterCustomizeScreen != 0) {
                SplitPlayer1JsrtplusVariants();
                NextMenu = 2;
            } else {
                NextMenu = 4;
            }
        }
    } else if (MenuTransitionState == 6) {
        NextMenu = BackMenu;
        if (GameKind.kind == 0) {
            ResetChampionshipProgress();
        }
        PlayMusicStream(1, -1, 0, 1);
    } else {
        MenuArrowBlinkUpdate();
        MenuJetSkiAlpha = 255.0f * (1.0f - lbl_8062D35C.progress);
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && lbl_8062D35C.state == 0 && lbl_806917A6 == JetSkis[0].character) {
            music = JetSkis[0].character + 16;
            if (music != GetPlayingMusicFileIdx()) {
                FadeOutMusic(10);
            }
            PlayMusicStream(music, -1, 0, 1);
            character = JetSkis[0].character;
            if (character >= 8) {
                character = 0;
            }
            voice = lbl_8016DC28[character].unk14;
            if (SoundTestCheatEnabled != 0 && JetSkis[0].character == SoundTestCheatCharacter) {
                voice = 221;
            }
            PlaySfx(voice, -VoiceVolSetting, 64);
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            MenuTransitionState = 2;
            InCharacterCustomizeScreen = 0;
            lbl_8069171E = 1;
            MenuFadeInOutVar = 255;
            lbl_80691DC0[0] = 1;
            if (PasswordAcceptedOrDolphinMode != 0 && GameKind.kind != 0 && GameKind.kind != 4) {
            PlaySfx(204, 127, 64);
            FadeOutMusic(15);
            JetSkis[0].committedCharacter = JetSkis[0].character;
            AssignCpuCharacters(1);
            ScreenTransitionFlags = 0xC0000000;
            lbl_80690FF0 = 9;
            MenuTransitionState = 7;
            NextMenu = -1;
            MenuFadeAlpha = 255;
            SpriteScale = 1.0f;
            return;
            }
            if (GameKind.kind != 5) {
                if (lbl_80691812 != 0) {
                PlaySfx(204, 127, 64);
                FadeOutMusic(10);
                JetSkis[0].committedCharacter = JetSkis[0].character;
                AssignCpuCharacters(1);
                ScreenTransitionFlags = 0xC0000000;
                lbl_80690FF0 = 9;
                MenuTransitionState = 7;
                NextMenu = -1;
                MenuFadeAlpha = 255;
                SpriteScale = 1.0f;
                return;
                }
                PlaySfx(217, 127, 64);
                LoadMenuTPL(&NextMenuSpritePtr, "MENUCRS.TPL");
                return;
            }
            PlaySfx(204, 127, 64);
            return;
        }
        if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && lbl_8062D35C.state == 0 && lbl_806917A6 == JetSkis[0].character) {
            PlaySfx(23, 127, 64);
            if (GetPlayingMusicFileIdx() >= 16) {
                FadeOutMusic(10);
            }
            InCharacterCustomizeScreen = 0;
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 2;
            lbl_8069170C = 0;
            MenuFadeInOutVar = 255;
            LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
            return;
        }
        if ((ButtonDownBitfield[0] & PAD_TRIGGER_Z) && lbl_8062D35C.state == 0 && lbl_806917A6 == JetSkis[0].character) {
            music = JetSkis[0].character + 16;
            if (music != GetPlayingMusicFileIdx()) {
                FadeOutMusic(10);
            }
            PlayMusicStream(music, -1, 0, 1);
            PlaySfx(24, 127, 64);
            lbl_8069173C = 1;
            MenuTransitionState = 2;
            lbl_8069171E = 1;
            InCharacterCustomizeScreen = 1;
            MenuFadeInOutVar = 255;
            CharToCourseTransitionVal = 0.0f;
            LoadPlayer1JsrtplusVariants();
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CST.TPL");
            return;
        }
        if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            SavedGameStateTimer = GameStateTimer;
            if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                lbl_8069171E = 1;
                if (lbl_806917A6 == JetSkis[0].character) {
                    lbl_806917A6 = JetSkis[0].character + 1;
                    lbl_806917A6 = lbl_806917A6 > 7 ? 0 : lbl_806917A6;
                } else {
                    lbl_8062D27C[lbl_806917A6].state = 4;
                    lbl_8062D27C[lbl_806917A6].speed = 0.4f;
                    lbl_806917A6++;
                    lbl_806917A6 = lbl_806917A6 > 7 ? 0 : lbl_806917A6;
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                lbl_8069171E = 1;
                if (lbl_806917A6 == JetSkis[0].character) {
                    lbl_806917A6 = JetSkis[0].character - 1;
                    lbl_806917A6 = lbl_806917A6 < 0 ? 7 : lbl_806917A6;
                } else {
                    lbl_8062D27C[lbl_806917A6].state = 4;
                    lbl_8062D27C[lbl_806917A6].speed = 0.4f;
                    lbl_806917A6--;
                    lbl_806917A6 = lbl_806917A6 < 0 ? 7 : lbl_806917A6;
                }
            }
        } else if (lbl_80691760 > 0 && JetSkis[0].character == lbl_806917A6 && lbl_8062D35C.state == 0) {
            lbl_80691760--;
            if (lbl_80691760 == 0) {
                music = JetSkis[0].character + 16;
                if (music != GetPlayingMusicFileIdx()) {
                    FadeOutMusic(10);
                }
                PlayMusicStream(music, -1, 0, 1);
            }
        }
        if (lbl_806917A6 != JetSkis[0].character && lbl_8062D35C.state == 0) {
            FadeOutMusic(15);
            lbl_80691760 = 15;
            lbl_8062D35C.state = 4;
            lbl_8062D35C.progress = 0.0f;
            lbl_8062D35C.speed = 0.2f;
        }
        if (MenuJetSkiAlpha == 0) {
            JetSkis[0].character = lbl_806917A6;
            JetSkis[0].customColorIdx = CustomColorIdxPerCharArray[JetSkis[0].character];
            JetSkis[0].accelSpeed = AccelSpeedPerCharArray[JetSkis[0].character];
            JetSkis[0].looseTight = LooseTightPerCharArray[JetSkis[0].character];
            StopTHPVideoAndFree();
            MenuMovieState = 0;
            MenuTransitionOpacityR.a = 0;
        }
        if (GameStateTimer - SavedGameStateTimer > 2.0f && MenuMovieState == 0 && MenuTransitionState != 2) {
            MenuMovieState = 1;
            LoadTPHMovie(CharMoviesPathArray[JetSkis[0].character], 1);
            StartTHPMoviePlayback();
            THPMovieUpdate();
        }
        MenuItemsHighlightUpdate(lbl_8062D27C, 8, lbl_806917A6, 26);
        MenuMovieFadeUpdate();
    }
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

// The name of the character under the cursor, animated like CourseSelectDrawCourseTitle.
void DrawCharacterSelectCursorCharSprite(void) {
    f32 t;

    switch (lbl_8062D35C.state) {
    case 0:
        if (lbl_8062D35C.unk16 != lbl_806917A6) {
            lbl_8062D35C.state = 1;
            lbl_8062D35C.speed = 0.2f;
        }
        break;
    case 1:
        lbl_8062D35C.progress += lbl_8062D35C.speed;
        lbl_8062D35C.progress = lbl_8062D35C.progress > 1.0f ? 1.0f : lbl_8062D35C.progress;
        if (1.0f == lbl_8062D35C.progress) {
            lbl_8062D35C.state = 3;
            lbl_8062D35C.unk16 = lbl_806917A6;
        }
        lbl_8062D35C.value = (1.0f - lbl_8062D35C.progress) + 0.8f * lbl_8062D35C.progress;
        break;
    case 4:
        lbl_8062D35C.progress += lbl_8062D35C.speed;
        lbl_8062D35C.progress = lbl_8062D35C.progress > 1.0f ? 1.0f : lbl_8062D35C.progress;
        lbl_8062D35C.unk18 = 0;
        if (1.0f == lbl_8062D35C.progress) {
            lbl_8062D35C.state = 3;
            lbl_8062D35C.unk16 = lbl_806917A6;
        }
        lbl_8062D35C.value = (1.0f - lbl_8062D35C.progress) + 0.8f * lbl_8062D35C.progress;
        break;
    case 2:
        lbl_8062D35C.value = 0.75f;
        lbl_8062D35C.state = 3;
        lbl_8062D35C.unk18 = 0;
        break;
    case 3:
        lbl_8062D35C.progress -= lbl_8062D35C.speed;
        lbl_8062D35C.progress = lbl_8062D35C.progress < 0.0f ? 0.0f : lbl_8062D35C.progress;
        if (0.0f == lbl_8062D35C.progress) {
            WaveBG_AddRippleRect(109, 290, 260, 60, 100);
            lbl_8062D35C.state = 0;
            lbl_8062D35C.value = 1.0f;
        } else if (lbl_8062D35C.progress >= 0.25f) {
            t = 1.818f * (lbl_8062D35C.progress - 0.2f);
            lbl_8062D35C.value = 1.1f * (1.0f - t) + 0.85f * t;
        } else {
            t = 1.818f * (lbl_8062D35C.progress - 0.2f);
            lbl_8062D35C.value = (1.0f - t) + 1.1f * t;
        }
        break;
    }
    CurrentMenuSpritePtr->descriptor = lbl_80172DCC[lbl_8062D35C.unk16];
    if (lbl_8062D35C.state != 0) {
        lbl_8062D35C.value = lbl_8062D35C.value < 0.1f ? 0.1f : lbl_8062D35C.value;
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_8062D35C.value;
        CurrentMenuSpritePtr->alpha = CurrentMenuSpritePtr->alpha > 255 ? 255 : CurrentMenuSpritePtr->alpha;
    }
    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 109, 290, lbl_8062D35C.progress, lbl_8062D35C.value);
    CurrentMenuSpritePtr->alpha = 255;
}

// Draws the menu movie and copies it to FrameBufCopy, while the menu is faded in enough.
// fabricated
static void CopyMovieFrame(void) {
    GXColor white = { 255, 255, 255, 255 };

    if (MenuFadeInOutVar > 128) {
        Setup2DRenderState();
        DrawTHPMovie(white);
        GXSetTexCopySrc(0, 5, 389, 279);
        GXSetTexCopyDst(389, 279, GX_TF_RGB565, GX_FALSE);
        GXCopyTex(FrameBufCopy, GX_FALSE);
        GXPixModeSync();
    }
}// The character select: the rider's movie in the frame, the name, the icon row and the stat bars, which grow or shrink
// one point per frame towards the selected character's values.
// TODO: frame-only, 0x18 bytes bigger with the color's argument copy just above it (see DrawFreeRoamCourseSelect).
void DrawCharacterSelect(void) {
    s32 fadeAlpha;
    s32 i;
    s32 j;
    s32 x;
    s32 y;
    s32 step;

    if (MenuMovieState != 0 && MenuMovieState != 9) {
        u8 alpha = MenuTransitionOpacityR.a;
        GXColor white = { 255, 255, 255, 255 };

        if (MenuFadeInOutVar > 128) {
            Setup2DRenderState();
            DrawTHPMovie(white);
            GXSetTexCopySrc(0, 5, 389, 279);
            GXSetTexCopyDst(389, 279, GX_TF_RGB565, GX_FALSE);
            GXCopyTex(FrameBufCopy, GX_FALSE);
            GXPixModeSync();
        }
        WaveBGDraw();
        if (MenuTransitionState == 4 || MenuTransitionState == 6) {
            MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
        }
        DrawMaskedFrameBufCopy(42, 88);
        MenuTransitionOpacityR.a = alpha;
    } else {
        WaveBGDraw();
    }
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = MenuModeTitleDescriptors[GameKind.kind];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (GameKind.kind != 5 && GameKind.kind != 4) {
        if (IsExhibition == 0) {
            CurrentMenuSpritePtr->descriptor = MenuDifficultyTitleDescriptors[GameKind.difficulty];
        } else {
            CurrentMenuSpritePtr->descriptor = 6;
        }
        DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    }
    CurrentMenuSpritePtr->descriptor = 25;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 42.0f, 88.0f);
    CurrentMenuSpritePtr->descriptor = 29;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 189.0f, 96.0f);
    CurrentMenuSpritePtr->color1 = 0xFFE785FF;
    CurrentMenuSpritePtr->descriptor = 14;
    DrawSpriteTinted(CurrentMenuSpritePtr, 190, 111);
    DrawCharacterSelectCursorCharSprite();
    DrawCharacterSelectIconRow();
    fadeAlpha = MenuFadeAlpha;
    if (MenuMovieState != 0 && MenuMovieState != 9) {
        lbl_80690A34 -= 10;
        lbl_80690A34 = lbl_80690A34 < 128 ? 128 : lbl_80690A34;
    } else {
        lbl_80690A34 += 10;
        lbl_80690A34 = lbl_80690A34 > 255 ? 255 : lbl_80690A34;
    }
    MenuFadeAlpha = (f32)(fadeAlpha * lbl_80690A34) / 255.0f;
    CurrentMenuSpritePtr->descriptor = 34;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 89.0f, 155.0f);
    for (i = 0, y = 165; i < 5; i++, y += 23) {
        if (i == 2) {
            y += 12;
        }
        if (SmthTopSpeedPoints[i] < CharacterStatBarValues[JetSkis[0].character][i]) {
            step = 1;
        } else if (SmthTopSpeedPoints[i] > CharacterStatBarValues[JetSkis[0].character][i]) {
            step = -1;
        } else {
            step = 0;
        }
        SmthTopSpeedPoints[i] += step;
        j = 0;
        x = 228;
        CurrentMenuSpritePtr->descriptor = 28;
        for (; j < SmthTopSpeedPoints[i]; j++, x += 11) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);
        }
        CurrentMenuSpritePtr->descriptor = 27;
        for (; j < 12; j++, x += 11) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);
        }
    }
    MenuFadeAlpha = fadeAlpha;
    UpdateMenuJetSki();
    DrawMenuJetSki();
    Setup2DRenderState();
    CurrentMenuSpritePtr->descriptor = 13;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);
    CurrentMenuSpritePtr->alpha = 255;
}

// TODO: frame-only: PAD_STACK(8) gives the frame, but white and its argument copy sit 8 bytes low
// (see DrawStuntModeCourseSelectFadeIn). Inline movie code instead of CopyMovieFrame put the copy below white.
void DrawCharacterSelectTransitionToCustomize(void) {
    s32 fadeAlpha;
    s32 i;
    s32 j;
    s32 x;
    s32 y;
    s32 step;
    PAD_STACK(8);

    if (MenuMovieState != 0 && MenuMovieState != 9) {
        CopyMovieFrame();
        WaveBGDraw();
        if (MenuTransitionState == 9 || MenuTransitionState == 11 || MenuTransitionState == 4 ||
            MenuTransitionState == 6) {
            MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
        }
        DrawMaskedFrameBufCopy(42, 88);
    } else {
        WaveBGDraw();
    }
    MenuFadeAlpha = 255;
    Setup2DRenderState();
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = MenuModeTitleDescriptors[GameKind.kind];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (GameKind.kind != 5 && GameKind.kind != 4) {
        if (IsExhibition == 0) {
            CurrentMenuSpritePtr->descriptor = MenuDifficultyTitleDescriptors[GameKind.difficulty];
        } else {
            CurrentMenuSpritePtr->descriptor = 6;
        }
        DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    }
    CurrentMenuSpritePtr->descriptor = 25;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 42.0f, 88.0f);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 29;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 189.0f, 96.0f);
    CurrentMenuSpritePtr->color1 = 0xFFE785FF;
    CurrentMenuSpritePtr->descriptor = 14;
    DrawSpriteTinted(CurrentMenuSpritePtr, 190, 111);
    MenuFadeAlpha = 255;
    DrawCharacterSelectCursorCharSprite();
    DrawCharacterSelectIconRow();
    if (MenuTransitionState == 1) {
        fadeAlpha = MenuFadeAlpha;
        if (MenuMovieState != 0 && MenuMovieState != 9) {
            lbl_80690A34 -= 10;
            lbl_80690A34 = lbl_80690A34 < 128 ? 128 : lbl_80690A34;
        } else {
            lbl_80690A34 += 10;
            lbl_80690A34 = lbl_80690A34 > 255 ? 255 : lbl_80690A34;
        }
        MenuFadeAlpha = (f32)(MenuFadeAlpha * lbl_80690A34) / 255.0f;
    } else {
        MenuFadeAlpha = MenuFadeInOutVar;
    }
    CurrentMenuSpritePtr->descriptor = 34;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 89.0f, 155.0f);
    for (i = 0, y = 165; i < 5; i++, y += 23) {
        if (i == 2) {
            y += 12;
        }
        if (SmthTopSpeedPoints[i] < CharacterStatBarValues[JetSkis[0].character][i]) {
            step = 1;
        } else if (SmthTopSpeedPoints[i] > CharacterStatBarValues[JetSkis[0].character][i]) {
            step = -1;
        } else {
            step = 0;
        }
        SmthTopSpeedPoints[i] += step;
        j = 0;
        x = 228;
        CurrentMenuSpritePtr->descriptor = 28;
        for (; j < SmthTopSpeedPoints[i]; j++, x += 11) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);
        }
        CurrentMenuSpritePtr->descriptor = 27;
        for (; j < 12; j++, x += 11) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);
        }
    }
    if (MenuTransitionState == 1) {
        MenuFadeAlpha = fadeAlpha;
    } else {
        MenuFadeAlpha = 255;
    }
    UpdateMenuJetSki();
    DrawMenuJetSki();
}

void DrawCharacterSelectFadeIn(void) {
    s32 t;
    s32 i;
    s32 j;
    s32 x;
    s32 y;
    s32 step;

    MenuFadeAlpha = MenuFadeInOutVar;
    WaveBGDraw();
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = MenuModeTitleDescriptors[GameKind.kind];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (GameKind.kind != 5 && GameKind.kind != 4) {
        if (IsExhibition == 0) {
            CurrentMenuSpritePtr->descriptor = MenuDifficultyTitleDescriptors[GameKind.difficulty];
        } else {
            CurrentMenuSpritePtr->descriptor = 6;
        }
        DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    }
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 25;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 42.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 25;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 29;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 189.0f, 96.0f);
    CurrentMenuSpritePtr->color1 = 0xFFE785FF;
    CurrentMenuSpritePtr->descriptor = 14;
    DrawSpriteTinted(CurrentMenuSpritePtr, 190, 111);
    MenuFadeAlpha = 255;
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        lbl_8062D35C.progress = 0.1f * (10.0f - t);
        lbl_8062D35C.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = lbl_80172DCC[lbl_8062D35C.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 109, 290, lbl_8062D35C.progress, lbl_8062D35C.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    DrawCharacterSelectIconRowDimmed();
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 34;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 89.0f, 155.0f);
    for (i = 0, y = 165; i < 5; i++, y += 23) {
        if (i == 2) {
            y += 12;
        }
        if (SmthTopSpeedPoints[i] < CharacterStatBarValues[JetSkis[0].character][i]) {
            step = 1;
        } else if (SmthTopSpeedPoints[i] > CharacterStatBarValues[JetSkis[0].character][i]) {
            step = -1;
        } else {
            step = 0;
        }
        SmthTopSpeedPoints[i] += step;
        j = 0;
        x = 228;
        CurrentMenuSpritePtr->descriptor = 28;
        for (; j < SmthTopSpeedPoints[i]; j++, x += 11) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);
        }
        CurrentMenuSpritePtr->descriptor = 27;
        for (; j < 12; j++, x += 11) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);
        }
    }
    UpdateMenuJetSki();
    DrawMenuJetSki();
}

void DrawCharacterSelectFadeOut(void) {
    s32 i;
    s32 j;
    s32 x;
    s32 y;
    s32 step;

    MenuFadeAlpha = MenuFadeInOutVar;
    if (MenuMovieState != 0 && MenuMovieState != 9) {
        u8 alpha = MenuTransitionOpacityR.a;

        WaveBGDraw();
        MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
        DrawMaskedFrameBufCopy(42, 88);
        MenuTransitionOpacityR.a = alpha;
    } else {
        u8 alpha = MenuTransitionOpacityR.a;

        MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
        WaveBGDraw();
        MenuTransitionOpacityR.a = alpha;
    }
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = MenuModeTitleDescriptors[GameKind.kind];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (GameKind.kind != 5 && GameKind.kind != 4) {
        if (IsExhibition == 0) {
            CurrentMenuSpritePtr->descriptor = MenuDifficultyTitleDescriptors[GameKind.difficulty];
        } else {
            CurrentMenuSpritePtr->descriptor = 6;
        }
        DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    }
    if (CharToCourseTransitionVal < 60.0f) {
        CurrentMenuSpritePtr->descriptor = 25;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 42.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 25;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 29;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 189.0f, 96.0f);
    CurrentMenuSpritePtr->color1 = 0xFFE785FF;
    CurrentMenuSpritePtr->descriptor = 14;
    DrawSpriteTinted(CurrentMenuSpritePtr, 190, 111);
    MenuFadeAlpha = 255;
    if (CharToCourseTransitionVal < 10.0f) {
        if (CharToCourseTransitionVal == 1.0f) {
            WaveBG_AddRippleRect(109, 290, 260, 60, 100);
        }
        lbl_8062D35C.progress = 0.1f * CharToCourseTransitionVal;
        lbl_8062D35C.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = lbl_80172DCC[lbl_8062D35C.unk16];
        lbl_8062D35C.value = lbl_8062D35C.value < 0.1f ? 0.1f : lbl_8062D35C.value;
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_8062D35C.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 109, 290, lbl_8062D35C.progress, lbl_8062D35C.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    DrawCharacterSelectIconRowDimmed();
    MenuFadeAlpha = 0.5f * MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 34;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 89.0f, 155.0f);
    for (i = 0, y = 165; i < 5; i++, y += 23) {
        if (i == 2) {
            y += 12;
        }
        if (SmthTopSpeedPoints[i] < CharacterStatBarValues[JetSkis[0].character][i]) {
            step = 1;
        } else if (SmthTopSpeedPoints[i] > CharacterStatBarValues[JetSkis[0].character][i]) {
            step = -1;
        } else {
            step = 0;
        }
        SmthTopSpeedPoints[i] += step;
        j = 0;
        x = 228;
        CurrentMenuSpritePtr->descriptor = 28;
        for (; j < SmthTopSpeedPoints[i]; j++, x += 11) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);
        }
        CurrentMenuSpritePtr->descriptor = 27;
        for (; j < 12; j++, x += 11) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);
        }
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    UpdateMenuJetSki();
    DrawMenuJetSki();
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

// The single player customize screen (custom color, acceleration, handling), reached from the character select.
// RecordsTabSelectionMaybe is the selected row here.
void CharacterCustomizeUpdate(void) {
    if (MenuTransitionState == 0) {
        MenuFadeInUpdate();
        return;
    }
    if (MenuTransitionState == 4) {
        if (lbl_80691DBE != 0 || WentForwardBackwardInMenus == 2) {
            if (WentForwardBackwardInMenus == 1) {
                MenuJetSkiAlpha = MenuFadeInOutVar;
            }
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
        }
    } else if (MenuTransitionState == 9) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal <= 60.0f) {
            MenuFadeInOutVar = 255.0f * (1.0f - CharToCourseTransitionVal / 60.0f);
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 70.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            if (WentForwardBackwardInMenus == 1) {
                MenuTransitionState = 10;
            } else {
                MenuTransitionState = 11;
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuJetSkiAlpha = MenuFadeInOutVar;
        return;
    }
    if (MenuTransitionState == 2) {
        lbl_8069173C = lbl_8069173C > 0 ? lbl_8069173C - 1 : 0;
        if (lbl_8069173C == 0 && lbl_80691DBE != 0) {
            InCharacterCustomizeScreen = 0;
            if (lbl_80691812 != 0) {
                lbl_8069170C = 0;
                MenuTransitionState = 4;
                WentForwardBackwardInMenus = 1;
            } else {
                WentForwardBackwardInMenus = 1;
                MenuTransitionState = 9;
                CharToCourseTransitionVal = 0.0f;
                lbl_8069170C = 1;
            }
        }
    } else if (MenuTransitionState == 5 || MenuTransitionState == 10) {
        JetSkis[0].committedCharacter = JetSkis[0].character;
        AssignCpuCharacters(1);
        NextMenu = 4;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        NextMenu = BackMenu;
    } else {
        MenuArrowBlinkUpdate();
        if ((ButtonDownBitfield[0] & PAD_BUTTON_B || ButtonDownBitfield[0] & PAD_TRIGGER_Z ||
             ButtonDownBitfield[0] & PAD_BUTTON_A) &&
            MenuTransitionState == 1) {
            if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
                PlaySfx(23, 127, 64);
            } else {
                PlaySfx(24, 127, 64);
            }
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 2;
            MenuFadeInOutVar = 255;
            InCharacterCustomizeScreen = 1;
            lbl_8069170C = 0;
            MenuTransitionOpacityR.a = 255;
            MenuMovieStartFadeOut();
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        if (MenuTransitionState == 1) {
            if (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
                SavedGameStateTimer = GameStateTimer;
                PlaySfx(146, 127, 64);
                if (ButtonDownBitfield[0] & PAD_BUTTON_DOWN) {
                    RecordsTabSelectionMaybe++;
                    RecordsTabSelectionMaybe = RecordsTabSelectionMaybe > 2 ? 0 : RecordsTabSelectionMaybe;
                } else if (ButtonDownBitfield[0] & PAD_BUTTON_UP) {
                    RecordsTabSelectionMaybe--;
                    RecordsTabSelectionMaybe = RecordsTabSelectionMaybe < 0 ? 2 : RecordsTabSelectionMaybe;
                }
            }
            if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
                SavedGameStateTimer = GameStateTimer;
                if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                switch (RecordsTabSelectionMaybe) {
                case 0:
                    JetSkis[0].customColorIdx--;
                    JetSkis[0].customColorIdx = JetSkis[0].customColorIdx < 0 ? 3 : JetSkis[0].customColorIdx;
                    CustomColorIdxPerCharArray[JetSkis[0].character] = JetSkis[0].customColorIdx;
                    break;
                case 1:
                    if (JetSkis[0].accelSpeed != 0) {
                        PlaySfx(198, 127, 64);
                    } else {
                        PlaySfx(203, 127, 64);
                    }
                    JetSkis[0].accelSpeed--;
                    JetSkis[0].accelSpeed = JetSkis[0].accelSpeed < 0 ? 0 : JetSkis[0].accelSpeed;
                    AccelSpeedPerCharArray[JetSkis[0].character] = JetSkis[0].accelSpeed;
                    ShakeWaveBGWater(JetSkis[0].accelSpeed * 11 + 186, 228, 5, 100);
                    break;
                case 2:
                    if (JetSkis[0].looseTight != 0) {
                        PlaySfx(198, 127, 64);
                    } else {
                        PlaySfx(203, 127, 64);
                    }
                    JetSkis[0].looseTight--;
                    JetSkis[0].looseTight = JetSkis[0].looseTight < 0 ? 0 : JetSkis[0].looseTight;
                    LooseTightPerCharArray[JetSkis[0].character] = JetSkis[0].looseTight;
                    ShakeWaveBGWater(JetSkis[0].looseTight * 11 + 186, 254, 5, 100);
                    break;
                }
                } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                switch (RecordsTabSelectionMaybe) {
                case 0:
                    JetSkis[0].customColorIdx++;
                    JetSkis[0].customColorIdx = JetSkis[0].customColorIdx > 3 ? 0 : JetSkis[0].customColorIdx;
                    CustomColorIdxPerCharArray[JetSkis[0].character] = JetSkis[0].customColorIdx;
                    break;
                case 1:
                    if (JetSkis[0].accelSpeed != 11) {
                        PlaySfx(198, 127, 64);
                    } else {
                        PlaySfx(203, 127, 64);
                    }
                    JetSkis[0].accelSpeed++;
                    JetSkis[0].accelSpeed = JetSkis[0].accelSpeed > 11 ? 11 : JetSkis[0].accelSpeed;
                    AccelSpeedPerCharArray[JetSkis[0].character] = JetSkis[0].accelSpeed;
                    ShakeWaveBGWater(JetSkis[0].accelSpeed * 11 + 186, 228, 5, 100);
                    break;
                case 2:
                    if (JetSkis[0].looseTight != 11) {
                        PlaySfx(198, 127, 64);
                    } else {
                        PlaySfx(203, 127, 64);
                    }
                    JetSkis[0].looseTight++;
                    JetSkis[0].looseTight = JetSkis[0].looseTight > 11 ? 11 : JetSkis[0].looseTight;
                    LooseTightPerCharArray[JetSkis[0].character] = JetSkis[0].looseTight;
                    ShakeWaveBGWater(JetSkis[0].looseTight * 11 + 186, 254, 5, 100);
                    break;
                }
                }
            }
        }
        MenuItemsHighlightUpdate(lbl_8062D378, 4, JetSkis[0].customColorIdx, 26);
    }
}

// The four custom color swatches of the character customize screen; the selected one makes ripples.
void DrawCustomizeColorSwatches(void) {
    s32 i;

    for (i = 0; i < 4; i++) {
        if (lbl_8062D378[i].state != 0) {
            CurrentMenuSpritePtr->descriptor = 15;
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, CustomColorSwatchX[i], 148, lbl_8062D378[i].progress,
                                    lbl_8062D378[i].value);
            CurrentMenuSpritePtr->descriptor = 16;
            CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[JetSkis[0].character][i];
            DrawSpriteTintedOnWater(CurrentMenuSpritePtr, CustomColorSwatchX[i], 148, lbl_8062D378[i].progress,
                                    lbl_8062D378[i].value);
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    for (i = 0; i < 4; i++) {
        if (lbl_8062D378[i].state == 0) {
            CurrentMenuSpritePtr->descriptor = 15;
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, CustomColorSwatchX[i], 148, lbl_8062D378[i].progress,
                                    lbl_8062D378[i].value);
            CurrentMenuSpritePtr->descriptor = 16;
            CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[JetSkis[0].character][i];
            DrawSpriteTintedOnWater(CurrentMenuSpritePtr, CustomColorSwatchX[i], 148, lbl_8062D378[i].progress,
                                    lbl_8062D378[i].value);
            if (lbl_8062D378[i].shakeWaterPending != 0) {
                WaveBG_AddRippleCircle(CustomColorSwatchX[i] + 31, 179, 32, 100);
                lbl_8062D378[i].shakeWaterPending = 0;
            } else if (RecordsTabSelectionMaybe == 0) {
                WaveBG_AddRippleCircle(CustomColorSwatchX[i] + 31, 179, 32, 70.0f * SinTable[lbl_806917A8 & 0xFFF]);
                lbl_8062D378[i].shakeWaterPending = 0;
                lbl_806917A8 = (lbl_806917A8 + 128) & 0xFFF;
            }
        }
    }
    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
}

// The character customize screen: the custom color swatches, then the acceleration and handling bars, with the
// selected row blinking.
// TODO: frame-only, 0x10 bytes short.
void DrawCharacterCustomize(void) {
    s32 i;
    s32 x;

    WaveBGDraw();
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = CustomizeModeTitleDescriptors[GameKind.kind];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (GameKind.kind != 5 && GameKind.kind != 4) {
        if (IsExhibition == 0) {
            CurrentMenuSpritePtr->descriptor = CustomizeDifficultyTitleDescriptors[GameKind.difficulty];
        } else {
            CurrentMenuSpritePtr->descriptor = 6;
        }
        DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    }
    CurrentMenuSpritePtr->descriptor = 23;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 42.0f, 88.0f);
    CurrentMenuSpritePtr->descriptor = CustomizeCharNameDescriptors[JetSkis[0].character];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 109.0f, 290.0f);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 12;
    DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 236.0f, 95.0f);
    CurrentMenuSpritePtr->color1 = 0xFFE785FF;
    CurrentMenuSpritePtr->descriptor = CustomizeRowDescriptors[RecordsTabSelectionMaybe];
    DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 236.0f, 111.0f);
    CurrentMenuSpritePtr->color1 = 0x004477FF;
    CurrentMenuSpritePtr->color2 = 0x94AAD6FF;
    CurrentMenuSpritePtr->descriptor = 11;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 64.0f, 219.0f);
    CurrentMenuSpritePtr->descriptor = 33;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 326.0f, 219.0f);
    CurrentMenuSpritePtr->descriptor = 22;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 64.0f, 245.0f);
    CurrentMenuSpritePtr->descriptor = 32;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 326.0f, 245.0f);
    DrawCustomizeColorSwatches();
    CurrentMenuSpritePtr->descriptor = 25;
    for (i = 0, x = 181; i < 12; i++, x += 11) {
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, 223.0f);
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, 249.0f);
    }
    CurrentMenuSpritePtr->descriptor = 26;
    switch (RecordsTabSelectionMaybe) {
    case 0:
        DrawSpriteUntinted(CurrentMenuSpritePtr, JetSkis[0].accelSpeed * 11 + 181, 223.0f);
        DrawSpriteUntinted(CurrentMenuSpritePtr, JetSkis[0].looseTight * 11 + 181, 249.0f);
        break;
    case 1:
        CurrentMenuSpritePtr->color1 =
            ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
            ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
            ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        CurrentMenuSpritePtr->color2 = 0xFDF666FF;
        DrawSpriteDuotone(CurrentMenuSpritePtr, JetSkis[0].accelSpeed * 11 + 181, 223.0f);
        DrawSpriteUntinted(CurrentMenuSpritePtr, JetSkis[0].looseTight * 11 + 181, 249.0f);
        CurrentMenuSpritePtr->descriptor = 11;
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 219);
        CurrentMenuSpritePtr->descriptor = 33;
        DrawSpriteTinted(CurrentMenuSpritePtr, 326, 219);
        break;
    case 2:
        CurrentMenuSpritePtr->color2 = 0xFDF666FF;
        DrawSpriteUntinted(CurrentMenuSpritePtr, JetSkis[0].accelSpeed * 11 + 181, 223.0f);
        CurrentMenuSpritePtr->color1 =
            ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
            ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
            ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        DrawSpriteDuotone(CurrentMenuSpritePtr, JetSkis[0].looseTight * 11 + 181, 249.0f);
        CurrentMenuSpritePtr->descriptor = 22;
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 245);
        CurrentMenuSpritePtr->descriptor = 32;
        DrawSpriteTinted(CurrentMenuSpritePtr, 326, 245);
        break;
    }
    MenuFadeAlpha = 255;
    UpdateMenuJetSki();
    DrawMenuJetSki();
}

// The character customize screen going to the course select: the character's name sinks into the water, then the
// course frame slides in.
// TODO: frame-only, 0x10 bytes short.
void DrawCharacterCustomizeFadeOut(void) {
    s32 i;
    s32 x;

    WaveBGDraw();
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = CustomizeModeTitleDescriptors[GameKind.kind];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (GameKind.kind != 5 && GameKind.kind != 4) {
        if (IsExhibition == 0) {
            CurrentMenuSpritePtr->descriptor = CustomizeDifficultyTitleDescriptors[GameKind.difficulty];
        } else {
            CurrentMenuSpritePtr->descriptor = 6;
        }
        DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    }
    if (CharToCourseTransitionVal < 10.0f) {
        f32 progress;
        f32 value;

        CurrentMenuSpritePtr->descriptor = 23;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 42.0f, 88.0f);
        progress = 0.1f * CharToCourseTransitionVal;
        value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        value = value < 0.1f ? 0.1f : value;
        CurrentMenuSpritePtr->descriptor = CustomizeCharNameDescriptors[JetSkis[0].character];
        // TODO: the alpha uses lbl_8062D35C.value, not value; a leftover from DrawCharacterSelectFadeOut?
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_8062D35C.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 109, 290, progress, value);
        CurrentMenuSpritePtr->alpha = 255;
    } else {
        CurrentMenuSpritePtr->descriptor = 23;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 12;
    DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 236.0f, 95.0f);
    CurrentMenuSpritePtr->color1 = 0xFFE785FF;
    CurrentMenuSpritePtr->descriptor = CustomizeRowDescriptors[RecordsTabSelectionMaybe];
    DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 236.0f, 111.0f);
    CurrentMenuSpritePtr->color1 = 0x004477FF;
    CurrentMenuSpritePtr->color2 = 0x94AAD6FF;
    CurrentMenuSpritePtr->descriptor = 11;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 64.0f, 219.0f);
    CurrentMenuSpritePtr->descriptor = 33;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 326.0f, 219.0f);
    CurrentMenuSpritePtr->descriptor = 22;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 64.0f, 245.0f);
    CurrentMenuSpritePtr->descriptor = 32;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 326.0f, 245.0f);
    DrawCustomizeColorSwatches();
    CurrentMenuSpritePtr->descriptor = 25;
    for (i = 0, x = 181; i < 12; i++, x += 11) {
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, 223.0f);
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, 249.0f);
    }
    CurrentMenuSpritePtr->descriptor = 26;
    switch (RecordsTabSelectionMaybe) {
    case 0:
        DrawSpriteUntinted(CurrentMenuSpritePtr, JetSkis[0].accelSpeed * 11 + 181, 223.0f);
        DrawSpriteUntinted(CurrentMenuSpritePtr, JetSkis[0].looseTight * 11 + 181, 249.0f);
        break;
    case 1:
        CurrentMenuSpritePtr->color1 =
            ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
            ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
            ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        CurrentMenuSpritePtr->color2 = 0xFDF666FF;
        DrawSpriteDuotone(CurrentMenuSpritePtr, JetSkis[0].accelSpeed * 11 + 181, 223.0f);
        DrawSpriteUntinted(CurrentMenuSpritePtr, JetSkis[0].looseTight * 11 + 181, 249.0f);
        CurrentMenuSpritePtr->descriptor = 11;
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 219);
        CurrentMenuSpritePtr->descriptor = 33;
        DrawSpriteTinted(CurrentMenuSpritePtr, 326, 219);
        break;
    case 2:
        CurrentMenuSpritePtr->color2 = 0xFDF666FF;
        DrawSpriteUntinted(CurrentMenuSpritePtr, JetSkis[0].accelSpeed * 11 + 181, 223.0f);
        CurrentMenuSpritePtr->color1 =
            ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
            ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
            ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        DrawSpriteDuotone(CurrentMenuSpritePtr, JetSkis[0].looseTight * 11 + 181, 249.0f);
        CurrentMenuSpritePtr->descriptor = 22;
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 245);
        CurrentMenuSpritePtr->descriptor = 32;
        DrawSpriteTinted(CurrentMenuSpritePtr, 326, 245);
        break;
    }
    MenuFadeAlpha = 255;
    UpdateMenuJetSki();
    DrawMenuJetSki();
}

void GoToMultiplayerCharacterSelectMenu(void) {
    s32 i;

    OSCheckHeap(MainHeap);
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        LoadMenuSprite(&CurrentMenuSpritePtr, "MENUMCHR.TPL", -1);
    }
    MultiplayerCharSelectUseSnapshot = 0;
    MultiplayerActiveControllerBitfield = 0;
    MultiplayerPortDroppedOut[0] = MultiplayerPortDroppedOut[1] = MultiplayerPortDroppedOut[2] =
        MultiplayerPortDroppedOut[3] = 0;
    MultiplayerCharSelectCountdownActive = 0;
    SavedGameStateTimer = GameStateTimer;
    BackMenu = 0;
    MultiplayerCharSelectPlayerState[0] = MultiplayerCharSelectPlayerState[1] = MultiplayerCharSelectPlayerState[2] =
        MultiplayerCharSelectPlayerState[3] = 0;
    // TODO: [2] twice and no [3], as in the original (a typo?).
    MultiplayerReadyArrowFrame[0] = MultiplayerReadyArrowFrame[1] = MultiplayerReadyArrowFrame[2] =
        MultiplayerReadyArrowFrame[2] = 0;
    for (i = 0; i < 4; i++) {
        JetSkis[i].character = lbl_80691784[i];
        JetSkis[i].customColorIdx = MultiplayerCustomColorIdx[i][JetSkis[i].character];
        JetSkis[i].looseTight = MultiplayerLooseTight[i][JetSkis[i].character];
        JetSkis[i].accelSpeed = MultiplayerAccelSpeed[i][JetSkis[i].character];
    }
    ResetTopSpeedPoints();
    for (i = 0; i < 8; i++) {
        MultiplayerCustomColorTaken[i][0] = MultiplayerCustomColorTaken[i][1] = MultiplayerCustomColorTaken[i][2] =
            MultiplayerCustomColorTaken[i][3] = 0;
        MultiplayerCharSelectStatBarsShown[i][0] = MultiplayerCharSelectStatBarsShown[i][1] =
            MultiplayerCharSelectStatBarsShown[i][2] = MultiplayerCharSelectStatBarsShown[i][3] =
                MultiplayerCharSelectStatBarsShown[i][4] = 0;
    }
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

// A player picks a character: A takes it (with the first free custom color), B goes back, left and right change it.
void MultiplayerCharacterSelectPickCharacter(s32 port) {
    if (ButtonDownBitfield[port] & PAD_BUTTON_A) {
        PlaySfx(24, 127, 64);
        JetSkis[PlayerPadChan[port]].customColorIdx =
            MultiplayerCustomColorIdx[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
        while (MultiplayerCustomColorTaken[JetSkis[PlayerPadChan[port]].character]
                                          [JetSkis[PlayerPadChan[port]].customColorIdx] != 0) {
            JetSkis[PlayerPadChan[port]].customColorIdx++;
            JetSkis[PlayerPadChan[port]].customColorIdx =
                JetSkis[PlayerPadChan[port]].customColorIdx > 3 ? 0 : JetSkis[PlayerPadChan[port]].customColorIdx;
        }
        MultiplayerCustomColorIdx[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character] =
            JetSkis[PlayerPadChan[port]].customColorIdx;
        JetSkis[PlayerPadChan[port]].looseTight =
            MultiplayerLooseTight[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
        JetSkis[PlayerPadChan[port]].accelSpeed =
            MultiplayerAccelSpeed[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
        MultiplayerCustomizeCursorRow[PlayerPadChan[port]] = 0;
        MultiplayerCharSelectPlayerState[PlayerPadChan[port]] = 1;
    } else if (ButtonDownBitfield[port] & PAD_BUTTON_B) {
        PlaySfx(23, 127, 64);
        MenuTransitionState = 4;
        WentForwardBackwardInMenus = 2;
        LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
    } else if (ButtonDownBitfield[port] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
        if (MultiplayerCharSelectCountdownActive == 0) {
            SavedGameStateTimer = GameStateTimer;
        }
        PlaySfx(26, 127, 64);
        if (ButtonDownBitfield[port] & PAD_BUTTON_RIGHT) {
            if (++JetSkis[PlayerPadChan[port]].character > 7) {
                JetSkis[PlayerPadChan[port]].character = 0;
            }
            lbl_80691784[PlayerPadChan[port]] = JetSkis[PlayerPadChan[port]].character;
            JetSkis[PlayerPadChan[port]].customColorIdx =
                MultiplayerCustomColorIdx[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
            JetSkis[PlayerPadChan[port]].looseTight =
                MultiplayerLooseTight[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
            JetSkis[PlayerPadChan[port]].accelSpeed =
                MultiplayerAccelSpeed[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
        } else if (ButtonDownBitfield[port] & PAD_BUTTON_LEFT) {
            if (--JetSkis[PlayerPadChan[port]].character < 0) {
                JetSkis[PlayerPadChan[port]].character = 7;
            }
            lbl_80691784[PlayerPadChan[port]] = JetSkis[PlayerPadChan[port]].character;
            JetSkis[PlayerPadChan[port]].customColorIdx =
                MultiplayerCustomColorIdx[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
            JetSkis[PlayerPadChan[port]].looseTight =
                MultiplayerLooseTight[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
            JetSkis[PlayerPadChan[port]].accelSpeed =
                MultiplayerAccelSpeed[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character];
        }
    }
}

// One player's input on the multiplayer customize panel: A takes the custom color and readies the player, B goes
// back to the character, up/down pick the row, and left/right change the color, acceleration or handling.
void MultiplayerCharacterSelectCustomize(s32 port) {
    s32 ready;
    s32 i;

    if (ButtonDownBitfield[port] & PAD_BUTTON_A) {
        ready = 0;
        while (MultiplayerCustomColorTaken[JetSkis[PlayerPadChan[port]].character][JetSkis[PlayerPadChan[port]].customColorIdx] != 0) {
            JetSkis[PlayerPadChan[port]].customColorIdx++;
            JetSkis[PlayerPadChan[port]].customColorIdx = JetSkis[PlayerPadChan[port]].customColorIdx > 3 ? 0 : JetSkis[PlayerPadChan[port]].customColorIdx;
        }
        MultiplayerCustomColorIdx[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character] = JetSkis[PlayerPadChan[port]].customColorIdx;
        MultiplayerReadyArrowFrame[PlayerPadChan[port]] = 0;
        MultiplayerCustomColorTaken[JetSkis[PlayerPadChan[port]].character][JetSkis[PlayerPadChan[port]].customColorIdx] = 1;
        MultiplayerCharSelectPlayerState[PlayerPadChan[port]] = 2;
        for (i = 0; i < GameKind.numPlayers; i++) {
            if (MultiplayerCharSelectPlayerState[PlayerPadChan[i]] == 2) {
                ready++;
            }
        }
        if (ready != GameKind.numPlayers) {
            PlaySfx(24, 127, 64);
        } else {
            PlaySfx(217, 127, 64);
        }
    } else if (ButtonDownBitfield[port] & PAD_BUTTON_B) {
        PlaySfx(23, 127, 64);
        MultiplayerCharSelectPlayerState[PlayerPadChan[port]] = 0;
    } else if (ButtonDownBitfield[port] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
        if (MultiplayerCharSelectCountdownActive == 0) {
            SavedGameStateTimer = GameStateTimer;
        }
        PlaySfx(146, 127, 64);
        if (ButtonDownBitfield[port] & PAD_BUTTON_DOWN) {
            MultiplayerCustomizeCursorRow[PlayerPadChan[port]]++;
            MultiplayerCustomizeCursorRow[PlayerPadChan[port]] =
                MultiplayerCustomizeCursorRow[PlayerPadChan[port]] > 2 ? 0 : MultiplayerCustomizeCursorRow[PlayerPadChan[port]];
        } else if (ButtonDownBitfield[port] & PAD_BUTTON_UP) {
            MultiplayerCustomizeCursorRow[PlayerPadChan[port]]--;
            MultiplayerCustomizeCursorRow[PlayerPadChan[port]] =
                MultiplayerCustomizeCursorRow[PlayerPadChan[port]] < 0 ? 2 : MultiplayerCustomizeCursorRow[PlayerPadChan[port]];
        }
    } else if (ButtonDownBitfield[port] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
        if (MultiplayerCharSelectCountdownActive == 0) {
            SavedGameStateTimer = GameStateTimer;
        }
        if (ButtonDownBitfield[port] & PAD_BUTTON_LEFT) {
            switch (MultiplayerCustomizeCursorRow[PlayerPadChan[port]]) {
            case 0:
                PlaySfx(26, 127, 64);
                JetSkis[PlayerPadChan[port]].customColorIdx--;
                JetSkis[PlayerPadChan[port]].customColorIdx = JetSkis[PlayerPadChan[port]].customColorIdx < 0 ? 3 : JetSkis[PlayerPadChan[port]].customColorIdx;
                while (MultiplayerCustomColorTaken[JetSkis[PlayerPadChan[port]].character][JetSkis[PlayerPadChan[port]].customColorIdx] != 0) {
                    JetSkis[PlayerPadChan[port]].customColorIdx--;
                    JetSkis[PlayerPadChan[port]].customColorIdx = JetSkis[PlayerPadChan[port]].customColorIdx < 0 ? 3 : JetSkis[PlayerPadChan[port]].customColorIdx;
                }
                MultiplayerCustomColorIdx[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character] = JetSkis[PlayerPadChan[port]].customColorIdx;
                break;
            case 1:
                if (JetSkis[PlayerPadChan[port]].accelSpeed != 0) {
                    PlaySfx(198, 127, 64);
                } else {
                    PlaySfx(203, 127, 64);
                }
                JetSkis[PlayerPadChan[port]].accelSpeed--;
                JetSkis[PlayerPadChan[port]].accelSpeed = JetSkis[PlayerPadChan[port]].accelSpeed < 0 ? 0 : JetSkis[PlayerPadChan[port]].accelSpeed;
                MultiplayerAccelSpeed[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character] = JetSkis[PlayerPadChan[port]].accelSpeed;
                break;
            case 2:
                if (JetSkis[PlayerPadChan[port]].looseTight != 0) {
                    PlaySfx(198, 127, 64);
                } else {
                    PlaySfx(203, 127, 64);
                }
                JetSkis[PlayerPadChan[port]].looseTight--;
                JetSkis[PlayerPadChan[port]].looseTight = JetSkis[PlayerPadChan[port]].looseTight < 0 ? 0 : JetSkis[PlayerPadChan[port]].looseTight;
                MultiplayerLooseTight[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character] = JetSkis[PlayerPadChan[port]].looseTight;
                break;
            }
        } else if (ButtonDownBitfield[port] & PAD_BUTTON_RIGHT) {
            switch (MultiplayerCustomizeCursorRow[PlayerPadChan[port]]) {
            case 0:
                PlaySfx(26, 127, 64);
                JetSkis[PlayerPadChan[port]].customColorIdx++;
                JetSkis[PlayerPadChan[port]].customColorIdx = JetSkis[PlayerPadChan[port]].customColorIdx > 3 ? 0 : JetSkis[PlayerPadChan[port]].customColorIdx;
                while (MultiplayerCustomColorTaken[JetSkis[PlayerPadChan[port]].character][JetSkis[PlayerPadChan[port]].customColorIdx] != 0) {
                    JetSkis[PlayerPadChan[port]].customColorIdx++;
                    JetSkis[PlayerPadChan[port]].customColorIdx = JetSkis[PlayerPadChan[port]].customColorIdx > 3 ? 0 : JetSkis[PlayerPadChan[port]].customColorIdx;
                }
                MultiplayerCustomColorIdx[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character] = JetSkis[PlayerPadChan[port]].customColorIdx;
                break;
            case 1:
                if (JetSkis[PlayerPadChan[port]].accelSpeed != 11) {
                    PlaySfx(198, 127, 64);
                } else {
                    PlaySfx(203, 127, 64);
                }
                JetSkis[PlayerPadChan[port]].accelSpeed++;
                JetSkis[PlayerPadChan[port]].accelSpeed = JetSkis[PlayerPadChan[port]].accelSpeed > 11 ? 11 : JetSkis[PlayerPadChan[port]].accelSpeed;
                MultiplayerAccelSpeed[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character] = JetSkis[PlayerPadChan[port]].accelSpeed;
                break;
            case 2:
                if (JetSkis[PlayerPadChan[port]].looseTight != 11) {
                    PlaySfx(198, 127, 64);
                } else {
                    PlaySfx(203, 127, 64);
                }
                JetSkis[PlayerPadChan[port]].looseTight++;
                JetSkis[PlayerPadChan[port]].looseTight = JetSkis[PlayerPadChan[port]].looseTight > 11 ? 11 : JetSkis[PlayerPadChan[port]].looseTight;
                MultiplayerLooseTight[PlayerPadChan[port]][JetSkis[PlayerPadChan[port]].character] = JetSkis[PlayerPadChan[port]].looseTight;
                break;
            }
        }
    }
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

// fabricated: the name. Moves the ready players' choices to the first jet skis, in order, so that the ready
// players become players 1 to n.
static inline void MultiplayerMoveReadyPlayersFirst(s32 ready) {
    s32 state[4];
    s32 i;
    s32 j;
    s32 n;

    state[0] = MultiplayerCharSelectPlayerState[0];
    state[1] = MultiplayerCharSelectPlayerState[1];
    state[2] = MultiplayerCharSelectPlayerState[2];
    state[3] = MultiplayerCharSelectPlayerState[3];
    for (i = 0, n = 0; i < 4 && n < ready; i++) {
        if (state[i] == 2) {
            n++;
            for (j = 0; j < i; j++) {
                if (state[j] != 2) {
                    JetSkis[j].character = JetSkis[i].character;
                    JetSkis[j].customColorIdx = JetSkis[i].customColorIdx;
                    JetSkis[j].looseTight = JetSkis[i].looseTight;
                    JetSkis[j].accelSpeed = JetSkis[i].accelSpeed;
                    state[j] = 2;
                    state[i] = 0;
                    break;
                }
            }
        }
    }
}

// TODO: 199 lines off. The original computes &JetSkis[i] and &state[i] from a zero i register in each copy of
// the helper's loop, unrolls the dropped-out loop with pointer steps, and its frame is 0x28 bigger.
// The multiplayer character select: each player picks a character, customizes it and readies up. When at least
// two players are ready a countdown starts; when it ends, or when every player is ready, the ready players go on
// to the course select. Players whose controller was unplugged are reset.
void MultiplayerCharacterSelectUpdate(void) {
    s32 used[4] = { 0 };
    s32 i;
    s32 ready;

    if (MenuTransitionState == 0) {
        GameKind.numPlayers = NumPads;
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
        NextMenu = 4;
        GameKind.numCharacters = GameKind.numPlayers;
        AssignCpuCharacters(GameKind.numPlayers);
    } else if (MenuTransitionState == 6) {
        MultiplayerActiveControllerBitfield = 0;
        NextMenu = BackMenu;
        MultiplayerPortDroppedOut[0] = MultiplayerPortDroppedOut[1] = MultiplayerPortDroppedOut[2] =
            MultiplayerPortDroppedOut[3] = 0;
        ResetControllerAssignments();
    } else {
        GameKind.numPlayers = NumPads;
        if (MultiplayerCharSelectCountdownActive == 0) {
            GameKind.numPlayers = NumPads;
        } else {
            for (i = ready = 0; i < NumPads; i++) {
                if (MultiplayerCharSelectPlayerState[PlayerPadChan[i]] == 2) {
                    ready++;
                }
            }
            if (ready <= 1) {
                MultiplayerCharSelectCountdownActive = 0;
                SavedGameStateTimer = GameStateTimer;
            } else if (GameKind.numPlayers > NumPads) {
                MultiplayerCharSelectCountdownActive = 0;
                SavedGameStateTimer = GameStateTimer;
                for (i = ready = 0; i < NumPads; i++) {
                    if (MultiplayerCharSelectPlayerState[PlayerPadChan[i]] == 2) {
                        ready++;
                    }
                }
                if (ready >= NumPads) {
                    lbl_8069173C = 1;
                    MenuTransitionState = 2;
                    memcpy(JetSkisMenuSnapshot, JetSkis, sizeof(JetSkisMenuSnapshot));
                    MultiplayerCharSelectUseSnapshot = 1;
                    MultiplayerMoveReadyPlayersFirst(ready);
                    GameKind.numPlayers = ready;
                    LoadMenuTPL(&NextMenuSpritePtr, "MENUCRS.TPL");
                    return;
                }
            }
        }
        MenuArrowBlinkUpdate();
        if (GameStateTimer - SavedGameStateTimer >= 10.0f) {
            for (i = ready = 0; i < 4; i++) {
                if (MultiplayerCharSelectPlayerState[i] == 2) {
                    ready++;
                }
            }
            if (ready < 2) {
                SavedGameStateTimer = GameStateTimer;
                MultiplayerCharSelectCountdownActive = 0;
                return;
            }
            lbl_8069173C = 1;
            MenuTransitionState = 2;
            memcpy(JetSkisMenuSnapshot, JetSkis, sizeof(JetSkisMenuSnapshot));
            MultiplayerCharSelectUseSnapshot = 1;
            for (i = 0; i < 4; i++) {
                if (MultiplayerCharSelectPlayerState[i] != 2) {
                    MultiplayerPortDroppedOut[i] = 1;
                }
            }
            AssignedPadChanMask = 0xFF;
            PollPadsAndMapControllers();
            MultiplayerMoveReadyPlayersFirst(ready);
            PlaySfx(217, 127, 64);
            GameKind.numPlayers = ready;
            LoadMenuTPL(&NextMenuSpritePtr, "MENUCRS.TPL");
            return;
        }
        for (i = ready = 0; i < NumPads; i++) {
            if (MultiplayerCharSelectPlayerState[PlayerPadChan[i]] == 2) {
                ready++;
            }
        }
        if (ready <= 1) {
            SavedGameStateTimer = GameStateTimer;
        } else if (GameKind.numPlayers > 2) {
            MultiplayerCharSelectCountdownActive = 1;
        }
        if (ready == GameKind.numPlayers && ready >= 2) {
            lbl_8069173C = 1;
            MenuTransitionState = 2;
            memcpy(JetSkisMenuSnapshot, JetSkis, sizeof(JetSkisMenuSnapshot));
            MultiplayerCharSelectUseSnapshot = 1;
            MultiplayerMoveReadyPlayersFirst(ready);
            LoadMenuTPL(&NextMenuSpritePtr, "MENUCRS.TPL");
            return;
        }
        for (i = 0; i < NumPads; i++) {
            used[PlayerPadChan[i]] = 1;
        }
        for (i = 0; i < 4; i++) {
            if (used[i] == 0 && MultiplayerCharSelectPlayerState[i] != 0) {
                if (MultiplayerCharSelectPlayerState[i] == 2) {
                    MultiplayerCustomColorTaken[JetSkis[i].character][JetSkis[i].customColorIdx] = 0;
                }
                MultiplayerCharSelectPlayerState[i] = 0;
                JetSkis[i].character = i;
                JetSkis[i].customColorIdx = 0;
                MultiplayerCharSelectStatBarsShown[i][0] = MultiplayerCharSelectStatBarsShown[i][1] =
                    MultiplayerCharSelectStatBarsShown[i][2] = MultiplayerCharSelectStatBarsShown[i][3] =
                        MultiplayerCharSelectStatBarsShown[i][4] = 0;
            }
        }
        for (i = 0; i < GameKind.numPlayers; i++) {
            switch (MultiplayerCharSelectPlayerState[PlayerPadChan[i]]) {
            case 0:
                MultiplayerCharacterSelectPickCharacter(i);
                break;
            case 1:
                MultiplayerCharacterSelectCustomize(i);
                break;
            case 2:
                MultiplayerCharacterSelectWaitReady(i);
                break;
            }
        }
        ResetControllerAssignments();
    }
}

// The four custom color swatches of one player's customize panel.
// TODO: our copies of the position initializers are emitted after the header's .rodata (like
// DrawMultiplayerCustomColorSwatches), and labelX/labelY load into swapped registers.
// The panel of one player while they pick a character: the portrait, the custom color, the stat bars filling up
// to the character's values, and the blinking cursor.
void DrawMultiplayerCharSelectPickPanel(s32 port) {
    s32 i;
    s32 j;
    s32 x;
    s32 step;
    s32 portraitX[4] = { 10, 320, 10, 320 };
    s32 portraitY[4] = { 202, 202, 385, 385 };
    s32 colorX[4] = { 61, 371, 61, 371 };
    s32 colorY[4] = { 125, 125, 308, 308 };
    s32 labelX[4] = { 189, 499, 189, 499 };
    s32 labelY[4] = { 97, 97, 280, 280 };
    s32 barX[4] = { 191, 501, 191, 501 };
    s32 barYTop[5] = { 114, 145, 178, 210, 242 };
    s32 barYBottom[5] = { 296, 328, 360, 392, 424 };
    s32 cursorX[4] = { 40, 350, 40, 350 };
    s32 cursorY[4] = { 154, 154, 337, 337 };

    CurrentMenuSpritePtr->descriptor = lbl_80172E2C[JetSkis[port].character];
    DrawSpriteUntinted(CurrentMenuSpritePtr, portraitX[port], portraitY[port]);
    CurrentMenuSpritePtr->descriptor = 24;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, cursorX[port], cursorY[port]);
    CurrentMenuSpritePtr->alpha = 255;
    CurrentMenuSpritePtr->descriptor = CustomColorDescriptors[JetSkis[port].character * 4 + JetSkis[port].customColorIdx];
    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);
    CurrentMenuSpritePtr->descriptor = 25;
    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);
    CurrentMenuSpritePtr->descriptor = 37;
    for (i = 0; i < 5; i++) {
        step = MultiplayerCharSelectStatBarsShown[port][i] < CharacterStatBarValues[JetSkis[port].character][i] ? 1
             : MultiplayerCharSelectStatBarsShown[port][i] > CharacterStatBarValues[JetSkis[port].character][i] ? -1
             : 0;
        MultiplayerCharSelectStatBarsShown[port][i] += step;
        for (j = 0, x = barX[port]; j < MultiplayerCharSelectStatBarsShown[port][i]; j++, x += 10) {
            if (port <= 1) {
                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYTop[i]);
            } else {
                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYBottom[i]);
            }
        }
    }
}

// TODO: the original builds the pooled .data base (CharacterStatBarValues) in the prologue, scheduled differently
// from ours, and its frame is 8 bytes bigger.
void DrawMultiplayerCustomColorSwatches(s32 port) {
    s32 xs[4] = { 194, 504, 194, 504 };
    s32 ys[4] = { 142, 142, 322, 322 };
    JetSki* snapshot = &JetSkisMenuSnapshot[port];
    JetSki* jetski = &JetSkis[port];
    s32 x = xs[port];
    s32 y = ys[port];
    s32 i;
    f32 scale;

    for (i = 0; i < 4; i++) {
        if (i == jetski->customColorIdx) {
            CurrentMenuSpritePtr->descriptor = 27;
            if (MultiplayerCharSelectUseSnapshot != 0) {
                CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[snapshot->character][i];
            } else {
                CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[jetski->character][i];
            }
            if (MultiplayerCustomizeCursorRow[port] == 0) {
                if (MultiplayerCharSelectPlayerState[port] < 2) {
                    scale = 0.7f + 0.3f * MenuArrowTransparencyVal;
                    DrawSpriteScaledCenteredTinted(CurrentMenuSpritePtr, x, y, scale, scale);
                } else {
                    DrawSpriteTinted(CurrentMenuSpritePtr, x, y);
                }
            } else {
                DrawSpriteTinted(CurrentMenuSpritePtr, x, y);
            }
        } else {
            CurrentMenuSpritePtr->descriptor = 27;
            if (MultiplayerCharSelectUseSnapshot != 0) {
                CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[snapshot->character][i];
            } else {
                CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[jetski->character][i];
            }
            DrawSpriteScaledCenteredTinted(CurrentMenuSpritePtr, x, y, 0.7f, 0.7f);
        }
        x += 20;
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

// TODO: frame-only, 0x18 bytes short; our copies of the position initializers are emitted after the header's
// .rodata (as in DrawMultiplayerCharSelectPickPanel).
// One player's customize panel on the multiplayer character select: the portrait, the custom color, the three rows
// with the selected one pulsing, the acceleration and handling markers, and the "ready" sign once A is pressed.
void DrawMultiplayerCharSelectCustomizePanel(s32 port) {
    s32 portraitX[4] = { 10, 320, 10, 320 };
    s32 portraitY[4] = { 202, 202, 385, 385 };
    s32 colorX[4] = { 61, 371, 61, 371 };
    s32 colorY[4] = { 125, 125, 308, 308 };
    s32 rowX[4] = { 189, 499, 189, 499 };
    s32 rowY[4] = { 124, 124, 304, 304 };
    s32 barX[4] = { 191, 501, 191, 501 };
    s32 barY[4] = { 181, 181, 361, 361 };
    s32 labelX[4] = { 189, 499, 189, 499 };
    s32 labelY[4] = { 179, 179, 359, 359 };
    s32 arrowX[4] = { 78, 401, 78, 401 };
    s32 arrowY[4] = { 137, 137, 317, 317 };
    s32 readyX[4] = { 0, 320, 0, 320 };
    s32 readyY[4] = { 87, 87, 267, 267 };
    s32 i;
    s32 y;

    CurrentMenuSpritePtr->descriptor = 31;
    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);
    if (MultiplayerCharSelectUseSnapshot != 0) {
        CurrentMenuSpritePtr->descriptor = lbl_80172E2C[JetSkisMenuSnapshot[port].character];
    } else {
        CurrentMenuSpritePtr->descriptor = lbl_80172E2C[JetSkis[port].character];
    }
    DrawSpriteUntinted(CurrentMenuSpritePtr, portraitX[port], portraitY[port]);
    if (MultiplayerCharSelectUseSnapshot != 0) {
        CurrentMenuSpritePtr->descriptor =
            CustomColorDescriptors[JetSkisMenuSnapshot[port].character * 4 + JetSkisMenuSnapshot[port].customColorIdx];
    } else {
        CurrentMenuSpritePtr->descriptor = CustomColorDescriptors[JetSkis[port].character * 4 + JetSkis[port].customColorIdx];
    }
    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);
    for (i = 0, y = rowY[port]; i < 3; i++, y += 36) {
        if (i == MultiplayerCustomizeCursorRow[port]) {
            if (MultiplayerCharSelectPlayerState[port] < 2) {
                CurrentMenuSpritePtr->color1 =
                    ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                    ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                    ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0xFFC800FF;
            }
            CurrentMenuSpritePtr->descriptor = MultiplayerCustomizeRowDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, rowX[port], y);
        } else {
            CurrentMenuSpritePtr->descriptor = MultiplayerCustomizeRowDescriptors[i];
            DrawSpriteUntinted(CurrentMenuSpritePtr, rowX[port], y);
        }
    }
    DrawMultiplayerCustomColorSwatches(port);
    CurrentMenuSpritePtr->descriptor = 37;
    switch (MultiplayerCustomizeCursorRow[port]) {
    case 0:
        if (MultiplayerCharSelectUseSnapshot != 0) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, barX[port] + JetSkisMenuSnapshot[port].accelSpeed * 10, barY[port]);
            DrawSpriteUntinted(CurrentMenuSpritePtr, barX[port] + JetSkisMenuSnapshot[port].looseTight * 10, barY[port] + 32);
        } else {
            DrawSpriteUntinted(CurrentMenuSpritePtr, barX[port] + JetSkis[port].accelSpeed * 10, barY[port]);
            DrawSpriteUntinted(CurrentMenuSpritePtr, barX[port] + JetSkis[port].looseTight * 10, barY[port] + 32);
        }
        break;
    case 1:
        if (MultiplayerCharSelectPlayerState[port] < 2) {
            CurrentMenuSpritePtr->color1 =
                ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        } else {
            CurrentMenuSpritePtr->color1 = 0xFFC800FF;
        }
        CurrentMenuSpritePtr->color2 = 0xFDF666FF;
        if (MultiplayerCharSelectUseSnapshot != 0) {
            DrawSpriteDuotone(CurrentMenuSpritePtr, barX[port] + JetSkisMenuSnapshot[port].accelSpeed * 10, barY[port]);
            DrawSpriteUntinted(CurrentMenuSpritePtr, barX[port] + JetSkisMenuSnapshot[port].looseTight * 10, barY[port] + 32);
        } else {
            DrawSpriteDuotone(CurrentMenuSpritePtr, barX[port] + JetSkis[port].accelSpeed * 10, barY[port]);
            DrawSpriteUntinted(CurrentMenuSpritePtr, barX[port] + JetSkis[port].looseTight * 10, barY[port] + 32);
        }
        break;
    case 2:
        CurrentMenuSpritePtr->color2 = 0xFDF666FF;
        if (MultiplayerCharSelectUseSnapshot != 0) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, barX[port] + JetSkisMenuSnapshot[port].accelSpeed * 10, barY[port]);
        } else {
            DrawSpriteUntinted(CurrentMenuSpritePtr, barX[port] + JetSkis[port].accelSpeed * 10, barY[port]);
        }
        if (MultiplayerCharSelectPlayerState[port] < 2) {
            CurrentMenuSpritePtr->color1 =
                ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        } else {
            CurrentMenuSpritePtr->color1 = 0xFFC800FF;
        }
        if (MultiplayerCharSelectUseSnapshot != 0) {
            DrawSpriteDuotone(CurrentMenuSpritePtr, barX[port] + JetSkisMenuSnapshot[port].looseTight * 10, barY[port] + 32);
        } else {
            DrawSpriteDuotone(CurrentMenuSpritePtr, barX[port] + JetSkis[port].looseTight * 10, barY[port] + 32);
        }
        break;
    }
    if (MultiplayerCharSelectPlayerState[port] == 2) {
        CurrentMenuSpritePtr->descriptor = port < 2 ? 45 : 44;
        DrawSpriteUntinted(CurrentMenuSpritePtr, readyX[port], readyY[port]);
        CurrentMenuSpritePtr->descriptor = 50;
        DrawSpriteUntinted(CurrentMenuSpritePtr, arrowX[port], arrowY[port] + ReadyArrowBobOffsets[MultiplayerReadyArrowFrame[port]]);
    }
}

// The multiplayer character select: a panel per player, and an empty frame for each controller that isn't playing.
// TODO: our copies of the xs, ys and used initializers are emitted after the header's .rodata (like DrawMultiplayerCustomColorSwatches); buf[44] is sized from the frame.
void MultiplayerCharacterSelectDraw(void) {
    s32 xs[4] = { 0, 320, 0, 320 };
    s32 ys[4] = { 87, 87, 267, 267 };
    s32 used[4] = { 0, 0, 0, 0 };
    char buf[44];
    s32 i;
    u32 color;

    WaveBGDraw();
    Setup2DRenderState();
    CurrentMenuSpritePtr->descriptor = 39;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 294.0f, 241.0f);
    DrawMultiplayerCharSelectDividerLines();
    CurrentMenuSpritePtr->descriptor = 18;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 23.0f, 98.0f);
    CurrentMenuSpritePtr->descriptor = 19;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 332.0f, 98.0f);
    CurrentMenuSpritePtr->descriptor = 20;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 23.0f, 278.0f);
    CurrentMenuSpritePtr->descriptor = 21;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 332.0f, 278.0f);
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 5;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (GameKind.unk10 != 0) {
        CurrentMenuSpritePtr->descriptor = 4;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = MultiplayerDifficultyTitleDescriptors[GameKind.difficulty];
        DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    }
    for (i = 0; i < GameKind.numPlayers; i++) {
        used[PlayerPadChan[i]] = 1;
        if (MultiplayerCharSelectPlayerState[PlayerPadChan[i]] == 0) {
            DrawMultiplayerCharSelectPickPanel(PlayerPadChan[i]);
        } else {
            DrawMultiplayerCharSelectCustomizePanel(PlayerPadChan[i]);
        }
    }
    for (i = 0; i < 4; i++) {
        if (used[i] == 0) {
            CurrentMenuSpritePtr->descriptor = i < 2 ? 45 : 44;
            DrawSpriteUntinted(CurrentMenuSpritePtr, xs[i], ys[i]);
            CurrentMenuSpritePtr->descriptor = 33;
            DrawSpriteUntinted(CurrentMenuSpritePtr, xs[i], ys[i]);
        }
    }
    if (MenuTransitionState == 1 && MultiplayerCharSelectCountdownActive == 1 && SavedGameStateTimer != GameStateTimer) {
        color = ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        CurrentMenuSpritePtr->descriptor = 67;
        DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 320.0f, 225.0f);
        SetFont(8);
        sprintf(buf, "%d", 10 - (s32)(GameStateTimer - SavedGameStateTimer));
        DrawTextCenteredX(320, 255, color, buf);
    }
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

// fabricated: an inline explains the 8 bytes of frame and the GameStateTimer load before the alpha store
static inline s32 MenuBlinkCounter(void) {
    return 10.0f * GameStateTimer;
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
        blink = MenuBlinkCounter();
        CurrentMenuSpritePtr->alpha = 255;
        if (blink & 1) {
            CurrentMenuSpritePtr->descriptor = GameKind.numPlayers - 1;
        }
    }
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes.
void GoToCourseSelectMenu(void) {
    CourseSelectDifficultyState* state;

    PAD_STACK(8);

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
    GhostPromptActive = 0;
    GhostPromptYes = 0;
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

void CourseSelectChampionshipUpdate(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];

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
    } else if (MenuTransitionState == 8) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal > 80.0f) {
            MenuFadeInOutVar = 255.0f * (CharToCourseTransitionVal - 80.0f) / 10.0f;
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 90.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            MenuTransitionState = 1;
            InCharacterCustomizeScreen = 0;
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionInUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
    } else if (MenuTransitionState == 9) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal <= 60.0f) {
            MenuFadeInOutVar = 255.0f * (1.0f - CharToCourseTransitionVal / 60.0f);
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 70.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            if (WentForwardBackwardInMenus == 1) {
                MenuTransitionState = 10;
            } else {
                MenuTransitionState = 11;
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionOutUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
    } else if (MenuTransitionState == 2) {
        lbl_8069173C--;
        if (lbl_8069173C == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
    } else {
        MenuArrowBlinkUpdate();
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0) {
            PlaySfx(0xCC, 0x7F, 0x40);
            lbl_80690FF0 = 9;
            GameKind.course = CourseMenuOrder[state->courseSelection];
            lbl_8069171E = 1;
            ScreenTransitionFlags = 0xC0000000;
            MenuTransitionState = 7;
            NextMenu = -1;
            MenuFadeAlpha = 255;
            SpriteScale = 1.0f;
            FadeOutMusic(15);
            return;
        }
        if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && 1.0f == MenuFadeInPulseValues[10] && WeatherOrRaceIndex == 0 &&
            lbl_80691812 == 0) {
            PlaySfx(0x17, 0x7F, 0x40);
            WentForwardBackwardInMenus = 2;
            MenuTransitionState = 9;
            CharToCourseTransitionVal = 0.0f;
            lbl_8069170C = 1;
            lbl_80691708 = 19;
            lbl_8069170A = -1;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        THPMovieUpdate();
        if (WeatherOrRaceIndex < NumCoursesForMode - 2) {
            if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
                lbl_8069171E = 1;
                SavedGameStateTimer = GameStateTimer;
                if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                    if (CourseSelectCycleCourse(-1) != 0) {
                        lbl_8069171E = 1;
                        MenuMovieStartFadeOut();
                    }
                } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                    if (CourseSelectCycleCourse(1) != 0) {
                        lbl_8069171E = 1;
                        MenuMovieStartFadeOut();
                    }
                }
            } else if (MenuMovieState == 9) {
                StopTHPVideoAndFree();
                MenuMovieState = 10;
            } else if (MenuMovieState == 12) {
                LoadTPHMovie(GetCourseMovieFilePath(), 1);
                MenuMovieState = 1;
            }
        }
        MenuItemsHighlightUpdate(lbl_80631AC8, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(lbl_80631BE0, 10, WeatherOrRaceIndex, -1);
    }
}

s32 HasUnlockedCourseVariantForWeatherMaybe(s32 course) {
    s16 first;
    s16 count;
    s16 i;
    u8 weather;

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
    weather = WeatherOrRaceIndex;
    for (i = first; i < first + count; i++) {
        if (weather == lbl_802C9FC4[course][i].weatherType && CourseVariantUnlocked[course][i] == 1) {
            return 1;
        }
    }
    return 0;
}

// TODO: 2 lines: the original sign-extends prev again (extsh) before it restores it. An s16 `prev`, an s16
// `tries` and a `(s16)prev` cast don't give it.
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

void CourseSelectTimeAttackUpdate(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 weather;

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
    } else if (MenuTransitionState == 8) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal > 80.0f) {
            MenuFadeInOutVar = 255.0f * (CharToCourseTransitionVal - 80.0f) / 10.0f;
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 90.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            MenuTransitionState = 1;
            InCharacterCustomizeScreen = 0;
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionInUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
        MenuItemsTransitionInUpdateMaybe(lbl_80631BE0, 10, WeatherOrRaceIndex);
    } else if (MenuTransitionState == 9) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal <= 60.0f) {
            MenuFadeInOutVar = 255.0f * (1.0f - CharToCourseTransitionVal / 60.0f);
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 70.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            if (WentForwardBackwardInMenus == 1) {
                MenuTransitionState = 10;
            } else {
                MenuTransitionState = 11;
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionOutUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
        weather = WeatherOrRaceIndex;
        if (CharToCourseTransitionVal < 20.0) {
            if (1.0f == CharToCourseTransitionVal) {
                lbl_80631BE0[weather].shakeWaterPending = 1;
            }
            lbl_80631BE0[weather].progress = 0.1f * CharToCourseTransitionVal;
            lbl_80631BE0[weather].value = 0.75f + 0.25f * ((30.0f - CharToCourseTransitionVal) / 30.0f);
        }
    } else if (MenuTransitionState == 2) {
        lbl_8069173C--;
        if (lbl_8069173C == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        if (lbl_80691812 == 1) {
            lbl_80691812 = 0;
        }
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
    } else {
        MenuArrowBlinkUpdate();
        if (ButtonDownBitfield[0] & PAD_BUTTON_A) {
            if (CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0 &&
                HasUnlockedCourseVariantForWeatherMaybe(CourseMenuOrder[state->courseSelection]) != 0) {
                s16 courseWeather = lbl_80632A70[CourseMenuOrder[state->courseSelection]][WeatherOrRaceIndex];

                // The ghost saved for this course, difficulty and weather: the first A press asks whether to race it.
                IsGhostDataLoadedMaybe = 0;
                if (LoadedGhostCourseId == CourseMenuOrder[state->courseSelection] && GameKind.difficulty == LoadedGhostDifficulty &&
                    courseWeather == LoadedGhostWeather) {
                    if (GhostPromptActive > 0) {
                        PlaySfx(0xCC, 0x7F, 0x40);
                        IsGhostDataLoadedMaybe = GhostPromptYes;
                        GameKind.course = CourseMenuOrder[state->courseSelection];
                        lbl_8069171E = 1;
                        ScreenTransitionFlags = 0xC0000000;
                        lbl_80690FF0 = 9;
                        MenuTransitionState = 7;
                        NextMenu = -1;
                        MenuFadeAlpha = 255;
                        SpriteScale = 1.0f;
                        FadeOutMusic(15);
                        return;
                    }
                    PlaySfx(0x18, 0x7F, 0x40);
                    GhostPromptActive++;
                    return;
                }
                PlaySfx(0xCC, 0x7F, 0x40);
                GameKind.course = CourseMenuOrder[state->courseSelection];
                lbl_8069171E = 1;
                ScreenTransitionFlags = 0xC0000000;
                lbl_80690FF0 = 9;
                MenuTransitionState = 7;
                NextMenu = -1;
                MenuFadeAlpha = 255;
                SpriteScale = 1.0f;
                FadeOutMusic(15);
                return;
            }
        }
        if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(0x17, 0x7F, 0x40);
            if (GhostPromptActive > 0) {
                GhostPromptYes = 0;
                GhostPromptActive = 0;
            } else {
                WentForwardBackwardInMenus = 2;
                MenuTransitionState = 9;
                CharToCourseTransitionVal = 0.0f;
                lbl_8069170C = 1;
                lbl_80691708 = 19;
                lbl_8069170A = -1;
                lbl_80691812 = 0;
                if (MenuMovieState != 0 && MenuMovieState != 9) {
                    MenuMovieStartFadeOut();
                }
                LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
                return;
            }
        }
        THPMovieUpdate();
        if (GhostPromptActive == 0) {
            if (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
                lbl_8069171E = 1;
                SavedGameStateTimer = GameStateTimer;
                if (ButtonDownBitfield[0] & PAD_BUTTON_UP) {
                    CourseSelectCycleWeather(-1);
                } else if (ButtonDownBitfield[0] & PAD_BUTTON_DOWN) {
                    CourseSelectCycleWeather(1);
                }
            } else if (MenuMovieState == 9) {
                StopTHPVideoAndFree();
                MenuMovieState = 10;
            } else if (MenuMovieState == 12) {
                LoadTPHMovie(GetCourseMovieFilePath(), 1);
                MenuMovieState = 1;
            }
        } else {
            if (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
                if (GhostPromptYes == 1 && (ButtonDownBitfield[0] & PAD_BUTTON_DOWN)) {
                    GhostPromptYes = 0;
                    PlaySfx(0x92, 0x7F, 0x40);
                } else if (GhostPromptYes == 0 && (ButtonDownBitfield[0] & PAD_BUTTON_UP)) {
                    GhostPromptYes = 1;
                    PlaySfx(0x92, 0x7F, 0x40);
                }
            }
            if (MenuMovieState == 9) {
                StopTHPVideoAndFree();
                MenuMovieState = 10;
            } else if (MenuMovieState == 12) {
                LoadTPHMovie(GetCourseMovieFilePath(), 1);
                MenuMovieState = 1;
            }
        }
        if (GhostPromptActive == 0) {
            if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
                SavedGameStateTimer = GameStateTimer;
                lbl_8069171E = 1;
                lbl_806917C0 = 1;
                lbl_806917C4 = 0.0f;
                if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                    if (CourseSelectCycleCourse(-1) != 0) {
                        lbl_8069171E = 1;
                        WeatherOrRaceIndex = 0;
                        MenuMovieStartFadeOut();
                    }
                } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                    if (CourseSelectCycleCourse(1) != 0) {
                        lbl_8069171E = 1;
                        WeatherOrRaceIndex = 0;
                        MenuMovieStartFadeOut();
                    }
                }
            } else if (MenuMovieState == 9) {
                StopTHPVideoAndFree();
                MenuMovieState = 10;
            } else if (MenuMovieState == 12) {
                LoadTPHMovie(GetCourseMovieFilePath(), 1);
                MenuMovieState = 1;
            }
        }
        MenuItemsHighlightUpdate(lbl_80631AC8, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(lbl_80631BE0, 10, WeatherOrRaceIndex, -1);
    }
}

void CourseSelectStuntModeUpdate(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];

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
    } else if (MenuTransitionState == 8) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal > 80.0f) {
            MenuFadeInOutVar = 255.0f * (CharToCourseTransitionVal - 80.0f) / 10.0f;
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 90.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            MenuTransitionState = 1;
            InCharacterCustomizeScreen = 0;
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionInUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
    } else if (MenuTransitionState == 9) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal <= 60.0f) {
            MenuFadeInOutVar = 255.0f * (1.0f - CharToCourseTransitionVal / 60.0f);
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 70.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            if (WentForwardBackwardInMenus == 1) {
                MenuTransitionState = 10;
            } else {
                MenuTransitionState = 11;
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionOutUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
    } else if (MenuTransitionState == 2) {
        lbl_8069173C--;
        if (lbl_8069173C == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        if (lbl_80691812 == 1) {
            lbl_80691812 = 0;
        }
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
    } else {
        MenuArrowBlinkUpdate();
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0) {
            PlaySfx(0xCC, 0x7F, 0x40);
            GameKind.course = CourseMenuOrder[state->courseSelection];
            lbl_8069171E = 1;
            ScreenTransitionFlags = 0xC0000000;
            lbl_80690FF0 = 9;
            MenuTransitionState = 7;
            NextMenu = -1;
            MenuFadeAlpha = 255;
            SpriteScale = 1.0f;
            FadeOutMusic(15);
            return;
        }
        if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(0x17, 0x7F, 0x40);
            WentForwardBackwardInMenus = 2;
            MenuTransitionState = 9;
            CharToCourseTransitionVal = 0.0f;
            lbl_8069170C = 1;
            lbl_80691708 = 19;
            lbl_8069170A = -1;
            lbl_80691812 = 0;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        THPMovieUpdate();
        if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            SavedGameStateTimer = GameStateTimer;
            lbl_8069171E = 1;
            lbl_806917C0 = 1;
            lbl_806917C4 = 0.0f;
            if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                if (CourseSelectCycleCourse(-1) != 0) {
                    lbl_8069171E = 1;
                    MenuMovieStartFadeOut();
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                if (CourseSelectCycleCourse(1) != 0) {
                    lbl_8069171E = 1;
                    MenuMovieStartFadeOut();
                }
            }
        } else if (MenuMovieState == 9) {
            StopTHPVideoAndFree();
            MenuMovieState = 10;
        } else if (MenuMovieState == 12) {
            LoadTPHMovie(GetCourseMovieFilePath(), 1);
            MenuMovieState = 1;
        }
        MenuItemsHighlightUpdate(lbl_80631AC8, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(lbl_80631BE0, 10, WeatherOrRaceIndex, -1);
    }
}

void CourseSelectFreeRoamUpdate(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];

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
    } else if (MenuTransitionState == 8) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal > 80.0f) {
            MenuFadeInOutVar = 255.0f * (CharToCourseTransitionVal - 80.0f) / 10.0f;
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 90.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            MenuTransitionState = 1;
            InCharacterCustomizeScreen = 0;
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionInUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
    } else if (MenuTransitionState == 9) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal <= 60.0f) {
            MenuFadeInOutVar = 255.0f * (1.0f - CharToCourseTransitionVal / 60.0f);
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 70.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            if (WentForwardBackwardInMenus == 1) {
                MenuTransitionState = 10;
            } else {
                MenuTransitionState = 11;
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionOutUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
    } else if (MenuTransitionState == 2) {
        lbl_8069173C--;
        if (lbl_8069173C == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        if (lbl_80691812 == 1) {
            lbl_80691812 = 0;
        }
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
    } else {
        MenuArrowBlinkUpdate();
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0) {
            PlaySfx(0xCC, 0x7F, 0x40);
            GameKind.course = CourseMenuOrder[state->courseSelection];
            lbl_8069171E = 1;
            ScreenTransitionFlags = 0xC0000000;
            lbl_80690FF0 = 9;
            MenuTransitionState = 7;
            NextMenu = -1;
            MenuFadeAlpha = 255;
            SpriteScale = 1.0f;
            FadeOutMusic(15);
            return;
        }
        if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(0x17, 0x7F, 0x40);
            WentForwardBackwardInMenus = 2;
            MenuTransitionState = 9;
            CharToCourseTransitionVal = 0.0f;
            lbl_8069170C = 1;
            lbl_80691708 = 19;
            lbl_8069170A = -1;
            lbl_80691812 = 0;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        THPMovieUpdate();
        if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            SavedGameStateTimer = GameStateTimer;
            lbl_8069171E = 1;
            lbl_806917C0 = 1;
            lbl_806917C4 = 0.0f;
            if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                if (CourseSelectCycleCourse(-1) != 0) {
                    lbl_8069171E = 1;
                    MenuMovieStartFadeOut();
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                if (CourseSelectCycleCourse(1) != 0) {
                    lbl_8069171E = 1;
                    MenuMovieStartFadeOut();
                }
            }
        } else if (MenuMovieState == 9) {
            StopTHPVideoAndFree();
            MenuMovieState = 10;
        } else if (MenuMovieState == 12) {
            LoadTPHMovie(GetCourseMovieFilePath(), 1);
            MenuMovieState = 1;
        }
        MenuItemsHighlightUpdate(lbl_80631AC8, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(lbl_80631BE0, 10, WeatherOrRaceIndex, -1);
    }
}

// TODO: 14 lines apart from registers: the original keeps &GameKind in a saved register for the whole function,
// where ours computes it again after MenuMovieStartFadeOut, and it loads 0.0f for lbl_806917C4 before the buttons.
// The `buttons` pointer explains the reloads of the buttons after each store and the frame (102 to 35 masked).
// Where `buttons` is declared or set (top, else block) changes nothing; rewrite_search found nothing.
void CourseSelectMultiplayerUpdate(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s32* buttons = ButtonDownBitfield;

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
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6) {
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
        MultiplayerActiveControllerBitfield = 0;
        MultiplayerPortDroppedOut[0] = MultiplayerPortDroppedOut[1] = MultiplayerPortDroppedOut[2] =
            MultiplayerPortDroppedOut[3] = 0;
    } else {
        MenuArrowBlinkUpdate();
        THPMovieUpdate();
        if ((*buttons & PAD_BUTTON_A) && CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0) {
            PlaySfx(0xCC, 0x7F, 0x40);
            if (GameKind.unk10 == 1) {
                lbl_80691460 = 3;
                GameKind.difficulty = CourseFirstDifficulty[CourseMenuOrder[state->courseSelection]];
                CourseSelectStates[GameKind.difficulty].courseSelection = state->courseSelection;
                GameKind.course = CourseMenuOrder[state->courseSelection];
                lbl_8069171E = 1;
                ScreenTransitionFlags = 0xC0000000;
                lbl_80690FF0 = 9;
                MenuTransitionState = 7;
                NextMenu = -1;
                MenuFadeAlpha = 255;
                SpriteScale = 1.0f;
                FadeOutMusic(15);
            } else if (HasUnlockedCourseVariantForWeatherMaybe(CourseMenuOrder[state->courseSelection]) != 0) {
                GameKind.course = CourseMenuOrder[state->courseSelection];
                lbl_8069171E = 1;
                ScreenTransitionFlags = 0xC0000000;
                lbl_80690FF0 = 9;
                MenuTransitionState = 7;
                NextMenu = -1;
                MenuFadeAlpha = 255;
                SpriteScale = 1.0f;
                FadeOutMusic(15);
            }
            return;
        }
        if (*buttons & PAD_BUTTON_B) {
            PlaySfx(0x17, 0x7F, 0x40);
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 2;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENUMCHR.TPL");
            return;
        }
        if (*buttons & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            lbl_8069171E = 1;
            SavedGameStateTimer = GameStateTimer;
            lbl_806917C0 = 1;
            lbl_806917C4 = 0.0f;
            if (*buttons & PAD_BUTTON_LEFT) {
                if (CourseSelectCycleCourse(-1) != 0) {
                    lbl_8069171E = 1;
                    WeatherOrRaceIndex = 0;
                    MenuMovieStartFadeOut();
                    if (GameKind.unk10 == 1) {
                        if (CourseMenuOrder[state->courseSelection] == 6) {
                            GameKind.difficulty = 1;
                            CourseSelectStates[GameKind.difficulty].courseSelection = state->courseSelection;
                        } else if (CourseMenuOrder[state->courseSelection] == 3) {
                            GameKind.difficulty = 2;
                            CourseSelectStates[GameKind.difficulty].courseSelection = state->courseSelection;
                        } else {
                            GameKind.difficulty = 0;
                            CourseSelectStates[GameKind.difficulty].courseSelection = state->courseSelection;
                        }
                    }
                }
            } else if (*buttons & PAD_BUTTON_RIGHT) {
                if (CourseSelectCycleCourse(1) != 0) {
                    lbl_8069171E = 1;
                    WeatherOrRaceIndex = 0;
                    MenuMovieStartFadeOut();
                    if (GameKind.unk10 == 1) {
                        if (CourseMenuOrder[state->courseSelection] == 6) {
                            GameKind.difficulty = 1;
                            CourseSelectStates[GameKind.difficulty].courseSelection = state->courseSelection;
                        } else if (CourseMenuOrder[state->courseSelection] == 3) {
                            GameKind.difficulty = 2;
                            CourseSelectStates[GameKind.difficulty].courseSelection = state->courseSelection;
                        } else {
                            GameKind.difficulty = 0;
                            CourseSelectStates[GameKind.difficulty].courseSelection = state->courseSelection;
                        }
                    }
                }
            }
        } else if (MenuMovieState == 9) {
            StopTHPVideoAndFree();
            MenuMovieState = 10;
        } else if (MenuMovieState == 12) {
            LoadTPHMovie(GetCourseMovieFilePath(), 1);
            MenuMovieState = 1;
        }
        if (GameKind.unk10 == 0) {
            if (*buttons & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
                lbl_8069171E = 1;
                SavedGameStateTimer = GameStateTimer;
                if (*buttons & PAD_BUTTON_UP) {
                    CourseSelectCycleWeather(-1);
                } else if (*buttons & PAD_BUTTON_DOWN) {
                    CourseSelectCycleWeather(1);
                }
            } else if (MenuMovieState == 9) {
                StopTHPVideoAndFree();
                MenuMovieState = 10;
            } else if (MenuMovieState == 12) {
                LoadTPHMovie(GetCourseMovieFilePath(), 1);
                MenuMovieState = 1;
            }
        }
        MenuItemsHighlightUpdate(lbl_80631AC8, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(lbl_80631BE0, 10, WeatherOrRaceIndex, -1);
    }
}

void CourseSelectExhibitionUpdate(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];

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
    } else if (MenuTransitionState == 8) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal > 80.0f) {
            MenuFadeInOutVar = 255.0f * (CharToCourseTransitionVal - 80.0f) / 10.0f;
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 90.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            MenuTransitionState = 1;
            InCharacterCustomizeScreen = 0;
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionInUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
    } else if (MenuTransitionState == 9) {
        CharToCourseTransitionVal += 1.0f;
        if (CharToCourseTransitionVal <= 60.0f) {
            MenuFadeInOutVar = 255.0f * (1.0f - CharToCourseTransitionVal / 60.0f);
        } else {
            MenuFadeInOutVar = 0;
        }
        if (CharToCourseTransitionVal >= 70.0f && (NextMenuSpritePtr == NULL || NextMenuSpritePtr->texNumDescriptors != 0)) {
            if (WentForwardBackwardInMenus == 1) {
                MenuTransitionState = 10;
            } else {
                MenuTransitionState = 11;
            }
        }
        MenuTransitionOpacityR.r = MenuTransitionOpacityR.g = MenuTransitionOpacityR.b = MenuFadeInOutVar;
        MenuArrowTransparencyVal = 0.0f;
        MenuItemsTransitionOutUpdateMaybe(lbl_80631AC8, 10, state->courseSelection);
    } else if (MenuTransitionState == 2) {
        lbl_8069173C--;
        if (lbl_8069173C == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
    } else {
        MenuArrowBlinkUpdate();
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0) {
            PlaySfx(0xCC, 0x7F, 0x40);
            GameKind.course = CourseMenuOrder[state->courseSelection];
            lbl_8069171E = 1;
            ScreenTransitionFlags = 0xC0000000;
            lbl_80690FF0 = 9;
            MenuTransitionState = 7;
            NextMenu = -1;
            MenuFadeAlpha = 255;
            SpriteScale = 1.0f;
            FadeOutMusic(15);
            return;
        }
        if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && 1.0f == MenuFadeInPulseValues[10]) {
            PlaySfx(0x17, 0x7F, 0x40);
            WentForwardBackwardInMenus = 2;
            MenuTransitionState = 9;
            CharToCourseTransitionVal = 0.0f;
            lbl_8069170C = 1;
            lbl_80691708 = 19;
            lbl_8069170A = -1;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        THPMovieUpdate();
        MenuItemsHighlightUpdate(lbl_80631AC8, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(lbl_80631BE0, 10, WeatherOrRaceIndex, -1);
    }
}

extern s16 CourseIconXNormal[];
extern s16 CourseIconXHard[];
extern s16 CourseIconXExpert[];
extern s16 CourseIconXFreeRoam[];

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

s16 CourseIconXNormal[5] = { 252, 300, 348, 396, 489 };
s16 CourseIconXHard[6] = { 228, 276, 324, 372, 420, 513 };
s16 CourseIconXExpert[7] = { 204, 252, 300, 348, 396, 444, 537 };
s16 CourseIconXFreeRoam[8] = { 180, 228, 276, 324, 372, 464, 512, 560 };

// TODO: frame-only: PAD_STACK stands in for 0x40 unexplained frame bytes, below the conversion slots.
// The original converts the place badge's y to float at run time, hoisted out of the loop, so it is not a literal
// there: `y` set before the second loop gives the same code, but it may be an inline's int parameter, which would
// also explain the frame.
// The championship's course icons: the unraced ones, then the raced ones with their finishing place, then the
// selected one.
void DrawChampionshipCourseIcons(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s32 y;
    s16 i;
    s16 n;
    s16* xs;
    PAD_STACK(0x40);

    if (GameKind.difficulty == 0) {
        xs = CourseIconXNormal;
    } else if (GameKind.difficulty == 1) {
        xs = CourseIconXHard;
    } else if (GameKind.difficulty == 2) {
        xs = CourseIconXExpert;
    }
    CurrentMenuSpritePtr->alpha = 120;
    for (i = n = 0; i < 10 && n < NumCoursesForMode; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (CourseInDifficulty[CourseMenuOrder[i]] == 0) {
                CurrentMenuSpritePtr->alpha = 255;
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->descriptor = 50;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->alpha = 120;
            } else if (state->champCourseRaced[CourseMenuOrder[i]] != 1 && lbl_80631AC8[i].state != 0) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
            }
            n++;
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    y = 393;
    for (i = n = 0; i < 10 && n < NumCoursesForMode; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (state->champCourseRaced[CourseMenuOrder[i]] == 1) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, lbl_80631AC8[i].value);
                if (ChampionshipCourseRank[CourseMenuOrder[i]] == -3) {
                    CurrentMenuSpritePtr->descriptor = 78;
                } else if (ChampionshipCourseRank[CourseMenuOrder[i]] == -2) {
                    CurrentMenuSpritePtr->descriptor = 77;
                } else {
                    CurrentMenuSpritePtr->descriptor = RankDescriptors[ChampionshipCourseRank[CourseMenuOrder[i]]];
                }
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                DrawSpriteScaledCentered(CurrentMenuSpritePtr, xs[n] + 6, y, lbl_80631AC8[i].value,
                                         lbl_80631AC8[i].value);
            }
            n++;
        }
    }
    for (i = n = 0; i < 10 && n < NumCoursesForMode; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (lbl_80631AC8[i].state == 0) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                if (lbl_80631AC8[i].shakeWaterPending != 0) {
                    ShakeWaveBGWater(xs[n] + 35, 404, 45, 100);
                    lbl_80631AC8[i].shakeWaterPending = 0;
                }
            }
            n++;
        }
    }
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes.
// Tried as inlines (no frame change): the choice of `xs` returning a pointer, and the water shake taking (i, x).
// The course icons: first the unselected ones (faded) and the locked ones, then the selected one.
void DrawCourseIcons(void) {
    s16 i;
    s16 n;
    s16* xs;
    PAD_STACK(4);

    if (IsExhibition == 1) {
        xs = ExhibitionCourseIconX;
    } else if (GameKind.kind == 4 || (GameKind.kind == 3 && GameKind.unk10 == 1)) {
        xs = CourseIconXFreeRoam;
    } else {
        if (GameKind.difficulty == 0) {
            if (GameKind.kind == 3 && GameKind.unk10 == 1) {
                xs = CourseIconXHard;
            } else {
                xs = CourseIconXNormal;
            }
        } else if (GameKind.difficulty == 1) {
            xs = CourseIconXHard;
        } else if (GameKind.difficulty == 2) {
            xs = CourseIconXExpert;
        }
    }
    CurrentMenuSpritePtr->alpha = 120;
    for (i = n = 0; i < 10 && n < NumCoursesForMode; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (CourseInDifficulty[CourseMenuOrder[i]] == 0) {
                CurrentMenuSpritePtr->alpha = 255;
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->descriptor = 50;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->alpha = 120;
            } else if (lbl_80631AC8[i].state != 0) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                if (CourseInDifficulty[CourseMenuOrder[i]] == 0) {
                    CurrentMenuSpritePtr->descriptor = 50;
                    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                            lbl_80631AC8[i].value);
                } else {
                    CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                            lbl_80631AC8[i].value);
                }
            }
            n++;
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    for (i = n = 0; i < 10 && n < NumCoursesForMode; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (CourseInDifficulty[CourseMenuOrder[i]] != 0 && lbl_80631AC8[i].state == 0) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                if (lbl_80631AC8[i].shakeWaterPending != 0) {
                    ShakeWaveBGWater(xs[n] + 35, 404, 45, 100);
                    lbl_80631AC8[i].shakeWaterPending = 0;
                }
            }
            n++;
        }
    }
}

void DrawTimeAttackCourseBestRecord(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];

    switch (GameKind.difficulty) {
    case 0:
        SetFont(0);
        if (BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][0].character == -1) {
            DrawText(340, 108, 0xFFE785FF, "---");
        } else {
            DrawText(340, 108, 0xFFE785FF, BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][0].name);
        }
        DrawRaceTime(390, 108, BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][0].timeMs, 0xFFE785FF,
                     0);
        break;
    case 1:
        SetFont(0);
        if (BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][0].character == -1) {
            DrawText(340, 108, 0xFFE785FF, "---");
        } else {
            DrawText(340, 108, 0xFFE785FF, BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][0].name);
        }
        DrawRaceTime(390, 108, BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][0].timeMs, 0xFFE785FF, 0);
        break;
    case 2:
        SetFont(0);
        if (BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][0].character == -1) {
            DrawText(340, 108, 0xFFE785FF, "---");
        } else {
            DrawText(340, 108, 0xFFE785FF, BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][0].name);
        }
        DrawRaceTime(390, 108, BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][0].timeMs, 0xFFE785FF,
                     0);
        break;
    }
}

void DrawStuntModeCourseSelectBestRecord(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    char str[64];
    char score[64];

    SetFont(0);
    switch (GameKind.difficulty) {
    case 0:
        if (StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][0].character == -1) {
            sprintf(str, "%s ", "---");
            sprintf(score, "%s", "-");
        } else {
            sprintf(str, "%s ", StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][0].name);
            sprintf(score, "%d", StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][0].timeMs);
        }
        break;
    case 1:
        if (StuntRecordsHard[CourseMenuOrder[state->courseSelection]][0].character == -1) {
            sprintf(str, "%s ", "---");
            sprintf(score, "%s", "-");
        } else {
            sprintf(str, "%s ", StuntRecordsHard[CourseMenuOrder[state->courseSelection]][0].name);
            sprintf(score, "%d", StuntRecordsHard[CourseMenuOrder[state->courseSelection]][0].timeMs);
        }
        break;
    case 2:
        if (StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][0].character == -1) {
            sprintf(str, "%s ", "---");
            sprintf(score, "%s", "-");
        } else {
            sprintf(str, "%s ", StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][0].name);
            sprintf(score, "%d", StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][0].timeMs);
        }
        break;
    }
    strcat(str, score);
    DrawTextCenteredX(410, 108, 0xFFE785FF, str);
}

// TODO: 63 lines off: the original keeps only pointsX on the stack and reloads 42 as a constant in the second
// loop, where ours spills frameX too; rewrite_search only found type changes with no support (iconX s16).
// The championship's day table: one row per race with its weather, the points of the races run so far, the
// selected race's waves and title, the total and the points needed to qualify.
void DrawChampionshipDayWeatherTable(void) {
    s32 total;
    s16 i;
    s16 weatherY;
    s16 frameY;
    s16 rowY;
    s32 iconX;
    s32 frameX;
    s32 labelX;
    s32 pointsX;
    s16 waves;
    s16 weather;
    char buf[48];
    s32 left;

    total = 0;
    SetFont(8);
    iconX = 136;
    frameX = 42;
    labelX = 43;
    pointsX = 159;
    weatherY = DayTableFirstWeatherY[GameKind.difficulty];
    frameY = DayTableFirstFrameY[GameKind.difficulty];
    rowY = DayTableFirstRowY[GameKind.difficulty];
    for (i = 0; i < NumCoursesForMode; i++, weatherY += 38, frameY += 38, rowY += 38) {
        GetCourseSfxEnvIdsMaybe_8009b9e0(i, &waves, &weather);
        if (i < WeatherOrRaceIndex) {
            CurrentMenuSpritePtr->descriptor = DayTableWeatherDescriptors[weather];
            CurrentMenuSpritePtr->color1 = 0x646464FF;
            DrawSpriteTinted(CurrentMenuSpritePtr, iconX, weatherY);
            CurrentMenuSpritePtr->descriptor = 87;
            DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
            CurrentMenuSpritePtr->color1 = 0x7392FFFF;
            CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
            if (ChampionshipCourseRank[lbl_80631DFC[i]] < 0 || lbl_80631DFC[i] < 0) {
                DrawTextRightAligned(159, rowY - 8, -1, "0");
                CurrentMenuSpritePtr->descriptor = 82;
                DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
            } else {
                total += ChampionshipPointsPerRank[ChampionshipCourseRank[lbl_80631DFC[i]]];
                sprintf(buf, "%d", ChampionshipPointsPerRank[ChampionshipCourseRank[lbl_80631DFC[i]]]);
                DrawTextRightAligned(159, rowY - 8, -1, buf);
                CurrentMenuSpritePtr->descriptor = 82;
                DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
            }
        } else if (i > WeatherOrRaceIndex) {
            if (i == WeatherOrRaceIndex + 1 || i == WeatherOrRaceIndex + 2) {
                CurrentMenuSpritePtr->descriptor = DayTableWeatherDescriptors[weather];
                DrawSpriteUntinted(CurrentMenuSpritePtr, iconX, weatherY);
            } else {
                CurrentMenuSpritePtr->descriptor = 60;
                CurrentMenuSpritePtr->alpha = 100;
                DrawSpriteUntinted(CurrentMenuSpritePtr, iconX, weatherY);
                CurrentMenuSpritePtr->alpha = 255;
            }
            if (i == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 88;
                DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = 89;
                DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
        }
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
    }
    weatherY = DayTableFirstSelectedWeatherY[GameKind.difficulty];
    frameY = DayTableFirstFrameY[GameKind.difficulty];
    rowY = DayTableFirstRowY[GameKind.difficulty];
    iconX = 118;
    for (i = 0; i < NumCoursesForMode; i++, weatherY += 38, frameY += 38, rowY += 38) {
        GetCourseSfxEnvIdsMaybe_8009b9e0(i, &waves, &weather);
        if (i == WeatherOrRaceIndex) {
            CurrentMenuSpritePtr->descriptor = 90;
            DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
            CurrentMenuSpritePtr->color1 =
                ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
            CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
            DrawSpriteUntinted(CurrentMenuSpritePtr, iconX, weatherY);
            if (GhostPromptActive == 0) {
                CurrentMenuSpritePtr->descriptor = DayTableWavesDescriptors[waves];
                DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 272.0f);
                if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
                    CurrentMenuSpritePtr->descriptor = 40;
                } else {
                    CurrentMenuSpritePtr->descriptor = DayTableRaceTitleDescriptors[i];
                }
                CurrentMenuSpritePtr->color1 = 0x166782FF;
                CurrentMenuSpritePtr->color2 = 0xFFFFFFFF;
                DrawSpriteDuotone(CurrentMenuSpritePtr, 330.0f, 91.0f);
            }
        }
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
    }
    CurrentMenuSpritePtr->descriptor = 91;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 40.0f, DayTableTotalY[GameKind.difficulty] + 5);
    CurrentMenuSpritePtr->descriptor = 92;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 36.0f, DayTableTotalLabelY[GameKind.difficulty]);
    if (NumCoursesForMode - 1 > WeatherOrRaceIndex) {
        sprintf(buf, "%d", total);
        DrawTextRightAligned(159, DayTableTotalY[GameKind.difficulty] - 5, -1, buf);
        CurrentMenuSpritePtr->descriptor = 82;
        DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, DayTableTotalY[GameKind.difficulty] + 10);
        CurrentMenuSpritePtr->color1 = 0xFFC800FF;
        CurrentMenuSpritePtr->descriptor = 79;
        DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 409.0f, 138.0f);
        SetFont(8);
        sprintf(buf, "%d", ChampionshipQualifyingPoints[GameKind.difficulty][WeatherOrRaceIndex]);
        DrawTextRightAligned(353, 130, CurrentMenuSpritePtr->color1, buf);
        if (WeatherOrRaceIndex >= 1) {
            CurrentMenuSpritePtr->descriptor = 80;
            DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 409.0f, 162.0f);
            left = ChampionshipQualifyingPoints[GameKind.difficulty][WeatherOrRaceIndex] - total;
            if (left < 0) {
                left = 0;
            }
            sprintf(buf, "%d", left);
            DrawTextRightAligned(484, 155, CurrentMenuSpritePtr->color1, buf);
        }
    } else {
        sprintf(buf, "%d", total);
        DrawTextRightAligned(159, DayTableTotalY[GameKind.difficulty] - 5, -1, buf);
        CurrentMenuSpritePtr->descriptor = 82;
        DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, DayTableTotalY[GameKind.difficulty] + 10);
    }
}

// TODO: about 180 lines off with the same instructions: the original spills x, pointsX, frameX and two colors to
// the stack in another order (see DrawChampionshipDayWeatherTable).
// DrawChampionshipDayWeatherTable while the course select fades in: the left column slides in and the
// points fade in.
void DrawChampionshipDayWeatherTableFadeIn(void) {
    s32 x;
    s32 total;
    s16 i;
    s16 weatherY;
    s16 frameY;
    s16 rowY;
    s32 iconX;
    s32 frameX;
    s32 labelX;
    s32 pointsX;
    s16 waves;
    s16 weather;
    char buf[48];
    s32 left;

    if (CharToCourseTransitionVal < 80.0f) {
        x = WeatherIconSlideX[(s32)CharToCourseTransitionVal - 70];
    } else {
        x = 0;
    }
    total = 0;
    SetFont(8);
    iconX = x + 136;
    frameX = x + 42;
    labelX = x + 43;
    pointsX = 159;
    weatherY = DayTableFirstWeatherY[GameKind.difficulty];
    frameY = DayTableFirstFrameY[GameKind.difficulty];
    rowY = DayTableFirstRowY[GameKind.difficulty];
    for (i = 0; i < NumCoursesForMode; i++, weatherY += 38, frameY += 38, rowY += 38) {
        GetCourseSfxEnvIdsMaybe_8009b9e0(i, &waves, &weather);
        if (i < WeatherOrRaceIndex) {
            CurrentMenuSpritePtr->descriptor = DayTableWeatherDescriptors[weather];
            CurrentMenuSpritePtr->color1 = 0x646464FF;
            DrawSpriteTinted(CurrentMenuSpritePtr, iconX, weatherY);
            CurrentMenuSpritePtr->descriptor = 87;
            DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
            CurrentMenuSpritePtr->color1 = 0x7392FFFF;
            CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
            if (CharToCourseTransitionVal > 30.0f) {
                MenuFadeAlpha = MenuFadeInOutVar;
                if (ChampionshipCourseRank[lbl_80631DFC[i]] < 0 || lbl_80631DFC[i] < 0) {
                    DrawTextRightAligned(159, rowY - 8, -1, "0");
                    CurrentMenuSpritePtr->descriptor = 82;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
                } else {
                    total += ChampionshipPointsPerRank[ChampionshipCourseRank[lbl_80631DFC[i]]];
                    sprintf(buf, "%d", ChampionshipPointsPerRank[ChampionshipCourseRank[lbl_80631DFC[i]]]);
                    DrawTextRightAligned(159, rowY - 8, -1, buf);
                    CurrentMenuSpritePtr->descriptor = 82;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
                }
                MenuFadeAlpha = 255;
            }
        } else if (i > WeatherOrRaceIndex) {
            if (i == WeatherOrRaceIndex + 1 || i == WeatherOrRaceIndex + 2) {
                CurrentMenuSpritePtr->descriptor = DayTableWeatherDescriptors[weather];
                DrawSpriteUntinted(CurrentMenuSpritePtr, iconX, weatherY);
            } else {
                CurrentMenuSpritePtr->descriptor = 60;
                CurrentMenuSpritePtr->alpha = 100;
                DrawSpriteUntinted(CurrentMenuSpritePtr, iconX, weatherY);
                CurrentMenuSpritePtr->alpha = 255;
            }
            if (i == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 88;
                DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = 89;
                DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
        }
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
    }
    weatherY = DayTableFirstSelectedWeatherY[GameKind.difficulty];
    frameY = DayTableFirstFrameY[GameKind.difficulty];
    rowY = DayTableFirstRowY[GameKind.difficulty];
    for (i = 0; i < NumCoursesForMode; i++, weatherY += 38, frameY += 38, rowY += 38) {
        GetCourseSfxEnvIdsMaybe_8009b9e0(i, &waves, &weather);
        if (i == WeatherOrRaceIndex) {
            CurrentMenuSpritePtr->descriptor = 90;
            DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
            CurrentMenuSpritePtr->color1 =
                ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
            CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
            DrawSpriteUntinted(CurrentMenuSpritePtr, x + 118, weatherY);
            if (GhostPromptActive == 0) {
                MenuFadeAlpha = MenuFadeInOutVar;
                CurrentMenuSpritePtr->descriptor = DayTableWavesDescriptors[waves];
                DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 272.0f);
                if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
                    CurrentMenuSpritePtr->descriptor = 40;
                } else {
                    CurrentMenuSpritePtr->descriptor = DayTableRaceTitleDescriptors[i];
                }
                CurrentMenuSpritePtr->color1 = 0x166782FF;
                CurrentMenuSpritePtr->color2 = 0xFFFFFFFF;
                DrawSpriteDuotone(CurrentMenuSpritePtr, 330.0f, 91.0f);
                MenuFadeAlpha = 255;
            }
        }
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
    }
    if (CharToCourseTransitionVal > 30.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->descriptor = 91;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 40.0f, DayTableTotalY[GameKind.difficulty] + 5);
        CurrentMenuSpritePtr->descriptor = 92;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 36.0f, DayTableTotalLabelY[GameKind.difficulty]);
        if (NumCoursesForMode - 1 > WeatherOrRaceIndex) {
            sprintf(buf, "%d", total);
            DrawTextRightAligned(159, DayTableTotalY[GameKind.difficulty] - 5, -1, buf);
            CurrentMenuSpritePtr->descriptor = 82;
            DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, DayTableTotalY[GameKind.difficulty] + 10);
            CurrentMenuSpritePtr->color1 = 0xFFC800FF;
            CurrentMenuSpritePtr->descriptor = 79;
            DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 409.0f, 138.0f);
            SetFont(8);
            sprintf(buf, "%d", ChampionshipQualifyingPoints[GameKind.difficulty][WeatherOrRaceIndex]);
            DrawTextRightAligned(353, 130, CurrentMenuSpritePtr->color1, buf);
            if (WeatherOrRaceIndex >= 1) {
                CurrentMenuSpritePtr->descriptor = 80;
                DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 409.0f, 162.0f);
                left = ChampionshipQualifyingPoints[GameKind.difficulty][WeatherOrRaceIndex] - total;
                if (left < 0) {
                    left = 0;
                }
                sprintf(buf, "%d", left);
                DrawTextRightAligned(484, 155, CurrentMenuSpritePtr->color1, buf);
            }
        } else {
            sprintf(buf, "%d", total);
            DrawTextRightAligned(159, DayTableTotalY[GameKind.difficulty] - 5, -1, buf);
            CurrentMenuSpritePtr->descriptor = 82;
            DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, DayTableTotalY[GameKind.difficulty] + 10);
        }
        MenuFadeAlpha = 255;
    }
}

// TODO: about 200 lines off, as DrawChampionshipDayWeatherTableFadeIn.
// DrawChampionshipDayWeatherTable while the course select fades out: the left column slides out and the
// points fade out.
void DrawChampionshipDayWeatherTableFadeOut(void) {
    s32 x;
    f32 t;
    s32 total;
    s16 i;
    s16 weatherY;
    s16 frameY;
    s16 rowY;
    s32 iconX;
    s32 frameX;
    s32 labelX;
    s32 pointsX;
    s16 waves;
    s16 weather;
    char buf[48];
    s32 left;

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
    total = 0;
    SetFont(8);
    iconX = x + 136;
    frameX = x + 42;
    labelX = x + 43;
    pointsX = 159;
    weatherY = DayTableFirstWeatherY[GameKind.difficulty];
    frameY = DayTableFirstFrameY[GameKind.difficulty];
    rowY = DayTableFirstRowY[GameKind.difficulty];
    for (i = 0; i < NumCoursesForMode; i++, weatherY += 38, frameY += 38, rowY += 38) {
        GetCourseSfxEnvIdsMaybe_8009b9e0(i, &waves, &weather);
        if (i < WeatherOrRaceIndex) {
            CurrentMenuSpritePtr->descriptor = DayTableWeatherDescriptors[weather];
            CurrentMenuSpritePtr->color1 = 0x646464FF;
            DrawSpriteTinted(CurrentMenuSpritePtr, iconX, weatherY);
            CurrentMenuSpritePtr->descriptor = 87;
            DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
            CurrentMenuSpritePtr->color1 = 0x7392FFFF;
            CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
            if (CharToCourseTransitionVal < 60.0f) {
                MenuFadeAlpha = MenuFadeInOutVar;
                if (ChampionshipCourseRank[lbl_80631DFC[i]] < 0 || lbl_80631DFC[i] < 0) {
                    DrawTextRightAligned(159, rowY - 8, -1, "0");
                    CurrentMenuSpritePtr->descriptor = 82;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
                } else {
                    total += ChampionshipPointsPerRank[ChampionshipCourseRank[lbl_80631DFC[i]]];
                    sprintf(buf, "%d", ChampionshipPointsPerRank[ChampionshipCourseRank[lbl_80631DFC[i]]]);
                    DrawTextRightAligned(159, rowY - 8, -1, buf);
                    CurrentMenuSpritePtr->descriptor = 82;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
                }
                MenuFadeAlpha = 255;
            }
        } else if (i > WeatherOrRaceIndex) {
            if (i == WeatherOrRaceIndex + 1 || i == WeatherOrRaceIndex + 2) {
                CurrentMenuSpritePtr->descriptor = DayTableWeatherDescriptors[weather];
                DrawSpriteUntinted(CurrentMenuSpritePtr, iconX, weatherY);
            } else {
                CurrentMenuSpritePtr->descriptor = 60;
                CurrentMenuSpritePtr->alpha = 100;
                DrawSpriteUntinted(CurrentMenuSpritePtr, iconX, weatherY);
                CurrentMenuSpritePtr->alpha = 255;
            }
            if (i == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 88;
                DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = 89;
                DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
        }
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
    }
    weatherY = DayTableFirstSelectedWeatherY[GameKind.difficulty];
    frameY = DayTableFirstFrameY[GameKind.difficulty];
    rowY = DayTableFirstRowY[GameKind.difficulty];
    for (i = 0; i < NumCoursesForMode; i++, weatherY += 38, frameY += 38, rowY += 38) {
        GetCourseSfxEnvIdsMaybe_8009b9e0(i, &waves, &weather);
        if (i == WeatherOrRaceIndex) {
            CurrentMenuSpritePtr->descriptor = 90;
            DrawSpriteUntinted(CurrentMenuSpritePtr, frameX, frameY);
            CurrentMenuSpritePtr->color1 =
                ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, labelX, rowY);
            CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
            DrawSpriteUntinted(CurrentMenuSpritePtr, x + 118, weatherY);
            if (GhostPromptActive == 0) {
                MenuFadeAlpha = MenuFadeInOutVar;
                CurrentMenuSpritePtr->descriptor = DayTableWavesDescriptors[waves];
                DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 272.0f);
                if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
                    CurrentMenuSpritePtr->descriptor = 40;
                } else {
                    CurrentMenuSpritePtr->descriptor = DayTableRaceTitleDescriptors[i];
                }
                CurrentMenuSpritePtr->color1 = 0x166782FF;
                CurrentMenuSpritePtr->color2 = 0xFFFFFFFF;
                DrawSpriteDuotone(CurrentMenuSpritePtr, 330.0f, 91.0f);
                MenuFadeAlpha = 255;
            }
        }
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
    }
    if (CharToCourseTransitionVal < 60.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->descriptor = 91;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 40.0f, DayTableTotalY[GameKind.difficulty] + 5);
        CurrentMenuSpritePtr->descriptor = 92;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 36.0f, DayTableTotalLabelY[GameKind.difficulty]);
        if (NumCoursesForMode - 1 > WeatherOrRaceIndex) {
            sprintf(buf, "%d", total);
            DrawTextRightAligned(159, DayTableTotalY[GameKind.difficulty] - 5, -1, buf);
            CurrentMenuSpritePtr->descriptor = 82;
            DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, DayTableTotalY[GameKind.difficulty] + 10);
            CurrentMenuSpritePtr->color1 = 0xFFC800FF;
            CurrentMenuSpritePtr->descriptor = 79;
            DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 409.0f, 138.0f);
            SetFont(8);
            sprintf(buf, "%d", ChampionshipQualifyingPoints[GameKind.difficulty][WeatherOrRaceIndex]);
            DrawTextRightAligned(353, 130, CurrentMenuSpritePtr->color1, buf);
            if (WeatherOrRaceIndex >= 1) {
                CurrentMenuSpritePtr->descriptor = 80;
                DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 409.0f, 162.0f);
                left = ChampionshipQualifyingPoints[GameKind.difficulty][WeatherOrRaceIndex] - total;
                if (left < 0) {
                    left = 0;
                }
                sprintf(buf, "%d", left);
                DrawTextRightAligned(484, 155, CurrentMenuSpritePtr->color1, buf);
            }
        } else {
            sprintf(buf, "%d", total);
            DrawTextRightAligned(159, DayTableTotalY[GameKind.difficulty] - 5, -1, buf);
            CurrentMenuSpritePtr->descriptor = 82;
            DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, DayTableTotalY[GameKind.difficulty] + 10);
        }
        MenuFadeAlpha = 255;
    }
}

// weatherIdx is s16, not u8: CourseSelectCycleWeather passes WeatherOrRaceIndex with no clrlwi.
s32 IsWeatherAvailableForCourse(s32 course, s16 weatherIdx) {
    s16 first;
    s16 count;
    s16 i;
    u8 weather;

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
    weather = weatherIdx;
    for (i = first; i < first + count; i++) {
        if (weather == lbl_802C9FC4[course][i].weatherType && CourseVariantUnlocked[course][i] == 1) {
            return 1;
        }
    }
    return 0;
}

// TODO: the frame is 8 bytes short (cause unknown, not TU-wide), and the original passes the extsh'd i (from the compare
// with WeatherOrRaceIndex) to IsWeatherAvailableForCourse where ours copies i, which shifts a few registers.
// The original converts the ghost icon's x (53) to float at run time and keeps it in a stack slot, so it is a
// variable there.
// The weather list of the course select: the unselected weathers first, then the selected one, with the ghost icon
// next to the weather that the saved ghost was raced in.
void DrawWeatherSelector(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 i;
    s16 courseWeather;
    s32 ghostX = 53;

    for (i = 0; i < 5; i++) {
        if (i != WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 23, WeatherSelectorIconY[i], lbl_80631BE0[i].progress,
                                        lbl_80631BE0[i].value);
                CurrentMenuSpritePtr->color1 = 1.0f == lbl_80631BE0[i].value ? 0xFFC800FF : 0x5EFF5EFF;
                CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, 110, WeatherSelectorLabelY[i],
                                              lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                courseWeather = lbl_80632A70[CourseMenuOrder[state->courseSelection]][i];
                if (GameKind.kind == 1 && LoadedGhostCourseId == CourseMenuOrder[state->courseSelection] &&
                    GameKind.difficulty == LoadedGhostDifficulty && courseWeather == LoadedGhostWeather) {
                    MenuFadeAlpha = 178;
                    CurrentMenuSpritePtr->descriptor = 43;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, ghostX, WeatherSelectorIconY[i] + 10 + GhostIconBobOffsets[GhostIconBobFrame]);
                    if (MenuTransitionState != 1) {
                        GhostIconBobFrame = 1;
                    } else if (GameStateFrameCounter & 1) {
                        GhostIconBobFrame++;
                        GhostIconBobFrame = GhostIconBobFrame >= 8 ? 0 : GhostIconBobFrame;
                    }
                    MenuFadeAlpha = 255;
                }
            } else {
                CurrentMenuSpritePtr->color1 = 0x282828FF;
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, 23, WeatherSelectorIconY[i],
                                              lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, 110, WeatherSelectorLabelY[i],
                                              lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
            }
        }
    }
    for (i = 0; i < 5; i++) {
        if (i == WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 23, WeatherSelectorIconY[i], lbl_80631BE0[i].progress,
                                        lbl_80631BE0[i].value);
                CurrentMenuSpritePtr->color1 =
                    ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                    ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                    ((s16)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
                courseWeather = lbl_80632A70[CourseMenuOrder[state->courseSelection]][WeatherOrRaceIndex];
                if (GameKind.kind == 1 && LoadedGhostCourseId == CourseMenuOrder[state->courseSelection] &&
                    GameKind.difficulty == LoadedGhostDifficulty && courseWeather == LoadedGhostWeather) {
                    CurrentMenuSpritePtr->descriptor = 43;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, ghostX, WeatherSelectorIconY[i] + 10 + GhostIconBobOffsets[GhostIconBobFrame]);
                    if (MenuTransitionState != 1) {
                        GhostIconBobFrame = 1;
                    } else if (GameStateFrameCounter & 1) {
                        GhostIconBobFrame++;
                        GhostIconBobFrame = GhostIconBobFrame >= 8 ? 0 : GhostIconBobFrame;
                    }
                }
            } else {
                CurrentMenuSpritePtr->color1 = 0x282828FF;
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, 23, WeatherSelectorIconY[i],
                                              lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                CurrentMenuSpritePtr->color1 = 0xE6E6E6FF;
            }
            CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, 110, WeatherSelectorLabelY[i]);
            if (lbl_80631BE0[i].shakeWaterPending != 0) {
                ShakeWaveBGWater(58, WeatherSelectorIconY[i] + 35, 45, 100);
                lbl_80631BE0[i].shakeWaterPending = 0;
            }
        }
    }
    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
}

// TODO: the same differences as DrawWeatherSelector: the frame is 8 bytes short and the copy of i passed to
// IsWeatherAvailableForCourse shifts registers.
// The weather list sliding in from the left, with the labels fading in once the transition passes 30.
void DrawWeatherSelectorFadeIn(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 i;
    s16 courseWeather;
    s16 x;
    s32 ghostX;

    if (CharToCourseTransitionVal < 80.0f) {
        x = WeatherIconSlideX[(s32)CharToCourseTransitionVal - 70];
    } else {
        x = 0;
    }
    ghostX = 53;
    for (i = 0; i < 5; i++) {
        if (i != WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i], lbl_80631BE0[i].progress,
                                        lbl_80631BE0[i].value);
                if (CharToCourseTransitionVal > 30.0f) {
                    MenuFadeAlpha = MenuFadeInOutVar;
                    CurrentMenuSpritePtr->color1 = 0x5EFF5EFF;
                    CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                    DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i],
                                                  lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                    courseWeather = lbl_80632A70[CourseMenuOrder[state->courseSelection]][i];
                    if (GameKind.kind == 1 && LoadedGhostCourseId == CourseMenuOrder[state->courseSelection] &&
                        GameKind.difficulty == LoadedGhostDifficulty && courseWeather == LoadedGhostWeather) {
                        MenuFadeAlpha = 178;
                        CurrentMenuSpritePtr->descriptor = 43;
                        DrawSpriteUntinted(CurrentMenuSpritePtr, ghostX, WeatherSelectorIconY[i] + 10 + GhostIconBobOffsets[GhostIconBobFrame]);
                        if (MenuTransitionState != 1) {
                            GhostIconBobFrame = 1;
                        } else if (GameStateFrameCounter & 1) {
                            GhostIconBobFrame++;
                            GhostIconBobFrame = GhostIconBobFrame >= 8 ? 0 : GhostIconBobFrame;
                        }
                    }
                    MenuFadeAlpha = 255;
                }
            } else {
                CurrentMenuSpritePtr->color1 = 0x282828FF;
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i],
                                              lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                if (CharToCourseTransitionVal > 30.0f) {
                    MenuFadeAlpha = MenuFadeInOutVar;
                    CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                    DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i],
                                                  lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                    MenuFadeAlpha = 255;
                }
            }
        }
    }
    for (i = 0; i < 5; i++) {
        if (i == WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i], lbl_80631BE0[i].progress,
                                        lbl_80631BE0[i].value);
                CurrentMenuSpritePtr->color1 =
                    ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                    ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                    ((s16)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0x282828FF;
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i],
                                              lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                CurrentMenuSpritePtr->color1 = 0xE6E6E6FF;
            }
            if (CharToCourseTransitionVal > 30.0f) {
                MenuFadeAlpha = MenuFadeInOutVar;
                CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                DrawSpriteTinted(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i]);
                courseWeather = lbl_80632A70[CourseMenuOrder[state->courseSelection]][WeatherOrRaceIndex];
                if (GameKind.kind == 1 && LoadedGhostCourseId == CourseMenuOrder[state->courseSelection] &&
                    GameKind.difficulty == LoadedGhostDifficulty && courseWeather == LoadedGhostWeather) {
                    CurrentMenuSpritePtr->descriptor = 43;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, ghostX, WeatherSelectorIconY[i] + 10 + GhostIconBobOffsets[GhostIconBobFrame]);
                    if (MenuTransitionState != 1) {
                        GhostIconBobFrame = 1;
                    } else if (GameStateFrameCounter & 1) {
                        GhostIconBobFrame++;
                        GhostIconBobFrame = GhostIconBobFrame >= 8 ? 0 : GhostIconBobFrame;
                    }
                }
            }
        }
    }
    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
}

// TODO: the same differences as DrawWeatherSelector: the frame is 8 bytes short and the copy of i passed to
// IsWeatherAvailableForCourse shifts registers.
// TODO: the original converts t to an int twice before the compare, as in DrawStuntModeCourseSelectWeatherFadeOut.
// The weather list sliding out to the left, with the labels fading out.
void DrawWeatherSelectorFadeOut(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 i;
    s16 courseWeather;
    s16 x;
    s32 ghostX;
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
    ghostX = 53;
    for (i = 0; i < 5; i++) {
        if (i != WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i], lbl_80631BE0[i].progress,
                                        lbl_80631BE0[i].value);
                if (CharToCourseTransitionVal < 60.0f) {
                    MenuFadeAlpha = MenuFadeInOutVar;
                    CurrentMenuSpritePtr->color1 = 0x5EFF5EFF;
                    CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                    DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i],
                                                  lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                    courseWeather = lbl_80632A70[CourseMenuOrder[state->courseSelection]][i];
                    if (GameKind.kind == 1 && LoadedGhostCourseId == CourseMenuOrder[state->courseSelection] &&
                        GameKind.difficulty == LoadedGhostDifficulty && courseWeather == LoadedGhostWeather) {
                        MenuFadeAlpha = 178;
                        CurrentMenuSpritePtr->descriptor = 43;
                        DrawSpriteUntinted(CurrentMenuSpritePtr, ghostX, WeatherSelectorIconY[i] + 10 + GhostIconBobOffsets[GhostIconBobFrame]);
                        if (MenuTransitionState != 1) {
                            GhostIconBobFrame = 1;
                        } else if (GameStateFrameCounter & 1) {
                            GhostIconBobFrame++;
                            GhostIconBobFrame = GhostIconBobFrame >= 8 ? 0 : GhostIconBobFrame;
                        }
                    }
                    MenuFadeAlpha = 255;
                }
            } else {
                CurrentMenuSpritePtr->color1 = 0x282828FF;
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i],
                                              lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                if (CharToCourseTransitionVal < 60.0f) {
                    MenuFadeAlpha = MenuFadeInOutVar;
                    CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                    DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i],
                                                  lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                    MenuFadeAlpha = 255;
                }
            }
        }
    }
    for (i = 0; i < 5; i++) {
        if (i == WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i], lbl_80631BE0[i].progress,
                                        lbl_80631BE0[i].value);
                CurrentMenuSpritePtr->color1 =
                    ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                    ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                    ((s16)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0x282828FF;
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i],
                                              lbl_80631BE0[i].progress, lbl_80631BE0[i].value);
                CurrentMenuSpritePtr->color1 = 0xE6E6E6FF;
            }
            if (CharToCourseTransitionVal < 60.0f) {
                MenuFadeAlpha = MenuFadeInOutVar;
                CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                DrawSpriteTinted(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i]);
                courseWeather = lbl_80632A70[CourseMenuOrder[state->courseSelection]][WeatherOrRaceIndex];
                if (GameKind.kind == 1 && LoadedGhostCourseId == CourseMenuOrder[state->courseSelection] &&
                    GameKind.difficulty == LoadedGhostDifficulty && courseWeather == LoadedGhostWeather) {
                    CurrentMenuSpritePtr->descriptor = 43;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, ghostX, WeatherSelectorIconY[i] + 10 + GhostIconBobOffsets[GhostIconBobFrame]);
                    if (MenuTransitionState != 1) {
                        GhostIconBobFrame = 1;
                    } else if (GameStateFrameCounter & 1) {
                        GhostIconBobFrame++;
                        GhostIconBobFrame = GhostIconBobFrame >= 8 ? 0 : GhostIconBobFrame;
                    }
                }
            }
        }
    }
    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
}

// TODO: the frames of the six weather fade functions are 0x20 bytes bigger than ours (the original's float
// conversion temps are at 0x30), and no local here explains it.
// PAD_STACK(0x20) or (0x24) gives the frame, so 8 or 9 dead 4-byte objects are missing.
// DrawExhibitionCourseSelectWeatherFadeIn pins the layout: `u8 _a[2..8]` declared first and PAD_STACK(0x1a) last
// match it, so the original has 2 to 8 bytes above waves and exactly 0x1a below weather.
// The originals have at least 16 statements too: ours of FreeRoam and Exhibition are auto-inlined by their FadeIn
// callers, which the original calls.
// Named constants don't explain it: in DrawExhibitionCourseSelectWeatherFadeIn, only 80.0f, 30.0f, the color and
// 255 keep a slot when named (16 bytes at most, short of the 0x1a + 2 needed); 83, 64 and 246 keep none, and a
// named 70 or 178.0f changes the code. They do add enough statements to stop the auto-inlining (callers 106 to 22).
// TODO: registers: the original keeps x in r8 and the difficulty in r9, ours the other way round.
// The lookup as an inline with `state` and `course` inside fixes them (30 to 22, see DrawStuntModeCourseSelect),
// but then this function is small enough for DrawStuntModeCourseSelectFadeIn to auto-inline it (22 to 112).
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

// The title of the selected course: it shrinks away when the selection changes, then grows back with the new one.
void CourseSelectDrawCourseTitle(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    f32 t;

    switch (lbl_80631CF8.state) {
    case 0:
        if (lbl_80631CF8.unk16 != state->courseSelection) {
            lbl_80631CF8.state = 1;
            lbl_80631CF8.speed = 0.2f;
        }
        break;
    case 1:
        lbl_80631CF8.progress += lbl_80631CF8.speed;
        lbl_80631CF8.progress = lbl_80631CF8.progress > 1.0f ? 1.0f : lbl_80631CF8.progress;
        if (1.0f == lbl_80631CF8.progress) {
            lbl_80631CF8.state = 3;
            lbl_80631CF8.unk16 = state->courseSelection;
        }
        lbl_80631CF8.value = (1.0f - lbl_80631CF8.progress) + 0.8f * lbl_80631CF8.progress;
        break;
    case 2:
        lbl_80631CF8.value = 0.75f;
        lbl_80631CF8.state = 3;
        break;
    case 3:
        lbl_80631CF8.progress -= lbl_80631CF8.speed;
        lbl_80631CF8.progress = lbl_80631CF8.progress < 0.0f ? 0.0f : lbl_80631CF8.progress;
        if (0.0f == lbl_80631CF8.progress) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
            lbl_80631CF8.state = 0;
            lbl_80631CF8.value = 1.0f;
        } else if (lbl_80631CF8.progress >= 0.25f) {
            t = 1.818f * (lbl_80631CF8.progress - 0.2f);
            lbl_80631CF8.value = 1.1f * (1.0f - t) + 0.85f * t;
        } else {
            t = 1.818f * (lbl_80631CF8.progress - 0.2f);
            lbl_80631CF8.value = (1.0f - t) + 1.1f * t;
        }
        break;
    }
    CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
    CurrentMenuSpritePtr->alpha = 255;
    if (lbl_80631CF8.state != 0) {
        lbl_80631CF8.value = lbl_80631CF8.value < 0.1f ? 0.1f : lbl_80631CF8.value;
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_80631CF8.value;
        CurrentMenuSpritePtr->alpha = CurrentMenuSpritePtr->alpha > 255 ? 255 : CurrentMenuSpritePtr->alpha;
    }
    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
    CurrentMenuSpritePtr->alpha = 255;
}



// The championship course select: the day's weather table instead of the weather selector.
// TODO: frame-only: PAD_STACK(16) gives the frame, but white and its argument copy sit 8 bytes low
// (see DrawStuntModeCourseSelectFadeIn).
void DrawChampionshipMenuCourseSelect(void) {
    s32 r, g, b;
    PAD_STACK(16);

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    CurrentMenuSpritePtr->descriptor = 65;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    DrawChampionshipDayWeatherTable();
    DrawChampionshipCourseIcons();
    CourseSelectDrawCourseTitle();
    if (GhostPromptActive == 1) {
        CurrentMenuSpritePtr->descriptor = 98;
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
        DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 166.0f);
        r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        if (GhostPromptYes != 0) {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        } else {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        }
    }
    if (NumCoursesForMode - 2 > WeatherOrRaceIndex) {
        CurrentMenuSpritePtr->descriptor = 20;
        CurrentMenuSpritePtr->color1 = 0xFFC800FF;
        CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
        DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
        CurrentMenuSpritePtr->alpha = 255;
    }
}

// TODO: frame-only: PAD_STACK(16) gives the frame, but white and its argument copy sit 8 bytes low
// (see DrawStuntModeCourseSelectFadeIn).
void DrawChampionshipMenuCourseSelectFadeIn(void) {
    s32 t;
    s32 r, g, b;
    PAD_STACK(16);

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawChampionshipDayWeatherTableFadeIn();
    DrawChampionshipCourseIcons();
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        lbl_80631CF8.progress = 0.1f * (10.0f - t);
        lbl_80631CF8.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    if (GhostPromptActive == 1) {
        CurrentMenuSpritePtr->descriptor = 98;
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
        DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 166.0f);
        r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        if (GhostPromptYes != 0) {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        } else {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        }
    }
}

// TODO: PAD_STACK stands in for 8 unexplained frame bytes (as in DrawStuntModeCourseSelectFadeOut).
void DrawChampionshipMenuCourseSelectFadeOut(void) {
    s32 r, g, b;
    u8 alpha = MenuTransitionOpacityR.a;
    PAD_STACK(8);

    WaveBGDraw();
    MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
    DrawMaskedFrameBufCopy(216, 88);
    MenuTransitionOpacityR.a = alpha;
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal < 60.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawChampionshipDayWeatherTableFadeOut();
    DrawChampionshipCourseIcons();
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        lbl_80631CF8.progress = 0.1f * CharToCourseTransitionVal;
        lbl_80631CF8.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        lbl_80631CF8.value = lbl_80631CF8.value < 0.1f ? 0.1f : lbl_80631CF8.value;
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_80631CF8.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    if (GhostPromptActive == 1) {
        CurrentMenuSpritePtr->descriptor = 98;
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
        DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 166.0f);
        r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        if (GhostPromptYes != 0) {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        } else {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        }
    }
}

// TODO: frame-only: PAD_STACK(8) gives the frame, but white and its argument copy sit 8 bytes low
// (see DrawStuntModeCourseSelectFadeIn).
void DrawTimeAttackCourseSelect(void) {
    s32 r, g, b;
    PAD_STACK(8);

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 4;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    CurrentMenuSpritePtr->descriptor = 65;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    CurrentMenuSpritePtr->descriptor = 14;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 363.0f, 96.0f);
    DrawTimeAttackCourseBestRecord();
    DrawWeatherSelector();
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    if (GhostPromptActive == 1) {
        CurrentMenuSpritePtr->descriptor = 56;
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
        DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 154.0f);
        r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        if (GhostPromptYes != 0) {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = 0x808080FF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        } else {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = 0x808080FF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        }
    }
    CurrentMenuSpritePtr->descriptor = 20;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
    CurrentMenuSpritePtr->alpha = 255;
    MenuFadeAlpha = 255;
}

// TODO: frame-only: PAD_STACK(8) gives the frame, but white and its argument copy sit 8 bytes low
// (see DrawStuntModeCourseSelectFadeIn).
void DrawTimeAttackCourseSelectFadeIn(void) {
    s32 t;
    s32 r, g, b;
    PAD_STACK(8);

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 4;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawWeatherSelectorFadeIn();
    DrawCourseIcons();
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        lbl_80631CF8.progress = 0.1f * (10.0f - t);
        lbl_80631CF8.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 14;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 363.0f, 96.0f);
    DrawTimeAttackCourseBestRecord();
    if (GhostPromptActive == 1) {
        CurrentMenuSpritePtr->descriptor = 56;
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
        DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 154.0f);
        r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        if (GhostPromptYes != 0) {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        } else {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        }
    }
    MenuFadeAlpha = 255;
}

void DrawTimeAttackCourseSelectFadeOut(void) {
    s32 r, g, b;
    u8 alpha = MenuTransitionOpacityR.a;

    WaveBGDraw();
    MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
    DrawMaskedFrameBufCopy(216, 88);
    MenuTransitionOpacityR.a = alpha;
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 4;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal < 60.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawWeatherSelectorFadeOut();
    DrawCourseIcons();
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        lbl_80631CF8.progress = 0.1f * CharToCourseTransitionVal;
        lbl_80631CF8.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        lbl_80631CF8.value = lbl_80631CF8.value < 0.1f ? 0.1f : lbl_80631CF8.value;
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_80631CF8.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 14;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 363.0f, 96.0f);
    DrawTimeAttackCourseBestRecord();
    if (GhostPromptActive == 1) {
        CurrentMenuSpritePtr->descriptor = 56;
        CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
        DrawSpriteUntintedCenteredX(CurrentMenuSpritePtr, 410.0f, 154.0f);
        r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
        if (GhostPromptYes != 0) {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        } else {
            CurrentMenuSpritePtr->descriptor = 99;
            CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 218.0f);
            CurrentMenuSpritePtr->descriptor = 67;
            CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            DrawSpriteTintedCenteredX(CurrentMenuSpritePtr, 410.0f, 253.0f);
        }
    }
    MenuFadeAlpha = 255;
}

// TODO: frame 0x38 bytes bigger (see DrawFreeRoamCourseSelect), and the original loads the difficulty once for both
// table lookups.
// Lead: the course/weather lookup as a `static inline s16` helper with a `state` pointer (the body of
// DrawStuntModeCourseSelectWeatherFadeIn) loads the difficulty once and grows the frame by 0x10 (32 to 24 masked),
// but the frame is still 0x28 short and the lis order differs; helpers that also draw the weather, or the movie
// block as a second inline, change nothing, so it was left out like in DrawExhibitionCourseSelect.
// The same inline in the weather fade functions (`GetStuntModeCourseWeather()`, fabricated) fixes their registers
// too, but makes DrawStuntModeCourseSelectWeatherFadeIn small enough to be auto-inlined (see its TODO).
// Taking `course` as a parameter, with `state` and `course` left in the caller, changes nothing.
// A `state` pointer local or a `difficulty` local without the inline did not help.
// The movie inline plus PAD_STACK(0x34) gives the frame (32 to 23).
void DrawStuntModeCourseSelect(void) {
    s16 course;
    s16 weather;

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 3;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    CurrentMenuSpritePtr->descriptor = 65;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    CurrentMenuSpritePtr->descriptor = 13;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 363.0f, 96.0f);
    DrawStuntModeCourseSelectBestRecord();
    course = CourseMenuOrder[CourseSelectStates[GameKind.difficulty].courseSelection];
    weather = lbl_802C9FC4[course][lbl_802CD2A0[course][GameKind.difficulty]].weatherType;
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 83.0f, 178.0f);
    CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
    CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
    DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    CurrentMenuSpritePtr->descriptor = 20;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
    CurrentMenuSpritePtr->alpha = 255;
    MenuFadeAlpha = 255;
}

// TODO: frame-only: PAD_STACK(16) gives the frame, but white and its argument copy sit 8 bytes lower than the
// original's, which has 8 bytes below white and 8 above the copy (like DrawMultiplayerCourseSelect).
// Tried: `u8 _[8]` first with PAD_STACK(8) (same), padding inside CopyMovieFrame (dropped, no change), the
// course title block as a static inline (no change).
void DrawStuntModeCourseSelectFadeIn(void) {
    s32 t;
    PAD_STACK(16);

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 3;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawStuntModeCourseSelectWeatherFadeIn();
    DrawCourseIcons();
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        lbl_80631CF8.progress = 0.1f * (10.0f - t);
        lbl_80631CF8.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 13;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 363.0f, 96.0f);
    DrawStuntModeCourseSelectBestRecord();
    MenuFadeAlpha = 255;
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes (one dead 4-byte object at the bottom of
// the frame; unlike DrawMaskedFrameBufCopy it has no integer size literals).
// `static inline void SetMenuFadeAlpha(s32 alpha)` called with MenuFadeInOutVar after DrawMenuHeaderRect(186)
// matches too (the copy of a global argument keeps a slot), but the same header breaks the matching
// DrawCharacterSelectFadeIn and DrawCharacterSelectFadeOut, whose conversion slots start at 0x8.
void DrawStuntModeCourseSelectFadeOut(void) {
    u8 alpha = MenuTransitionOpacityR.a;
    PAD_STACK(4);

    WaveBGDraw();
    MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
    DrawMaskedFrameBufCopy(216, 88);
    MenuTransitionOpacityR.a = alpha;
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 3;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal < 60.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawStuntModeCourseSelectWeatherFadeOut();
    DrawCourseIcons();
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 13;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 363.0f, 96.0f);
    DrawStuntModeCourseSelectBestRecord();
    MenuFadeAlpha = 255;
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        lbl_80631CF8.progress = 0.1f * CharToCourseTransitionVal;
        lbl_80631CF8.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        lbl_80631CF8.value = lbl_80631CF8.value < 0.1f ? 0.1f : lbl_80631CF8.value;
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_80631CF8.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
}

// TODO: the original's frame is 0x30 bytes bigger, and it computes the CourseSelectStates address in other registers.
// CopyMovieFrame puts the color's argument copy above white, like the original (see DrawMultiplayerCourseSelect).
void DrawFreeRoamCourseSelect(void) {
    s16 weather;

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 1;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 65;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[GameKind.difficulty].courseSelection]][20].weatherType;
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 83.0f, 178.0f);
    CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
    CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
    DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    CurrentMenuSpritePtr->descriptor = 20;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
    CurrentMenuSpritePtr->alpha = 255;
    MenuFadeAlpha = 255;
}

// TODO: ours inlines DrawFreeRoamCourseSelectWeatherFadeIn, which the original calls: the original callee must be
// bigger than ours (its frame is 0x20 bigger too).
void DrawFreeRoamCourseSelectFadeIn(void) {
    s32 t;

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 1;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        lbl_80631CF8.progress = 0.1f * (10.0f - t);
        lbl_80631CF8.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    DrawFreeRoamCourseSelectWeatherFadeIn();
    DrawCourseIcons();
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes (one dead 4-byte object at the bottom of
// the frame; unlike DrawMaskedFrameBufCopy it has no integer size literals).
// `static inline void SetMenuFadeAlpha(s32 alpha)` called with MenuFadeInOutVar after DrawMenuHeaderRect(186)
// matches too (the copy of a global argument keeps a slot), but the same header breaks the matching
// DrawCharacterSelectFadeIn and DrawCharacterSelectFadeOut, whose conversion slots start at 0x8.
void DrawFreeRoamCourseSelectFadeOut(void) {
    u8 alpha = MenuTransitionOpacityR.a;
    PAD_STACK(4);

    WaveBGDraw();
    MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
    DrawMaskedFrameBufCopy(216, 88);
    MenuTransitionOpacityR.a = alpha;
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 1;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (CharToCourseTransitionVal < 60.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawFreeRoamCourseSelectWeatherFadeOut();
    DrawCourseIcons();
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        lbl_80631CF8.progress = 0.1f * CharToCourseTransitionVal;
        lbl_80631CF8.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        lbl_80631CF8.value = lbl_80631CF8.value < 0.1f ? 0.1f : lbl_80631CF8.value;
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_80631CF8.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
}

// TODO: like DrawStuntModeCourseSelect.
void DrawMultiplayerStuntModeCourseSelect(void) {
    u8 alpha = MenuTransitionOpacityR.a;
    s16 course;
    s16 weather;

    CopyMovieFrame();
    WaveBGDraw();
    if (MenuTransitionState == 4) {
        MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
    }
    DrawMaskedFrameBufCopy(216, 88);
    MenuTransitionOpacityR.a = alpha;
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 2;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 9;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    CurrentMenuSpritePtr->descriptor = 65;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    course = CourseMenuOrder[CourseSelectStates[GameKind.difficulty].courseSelection];
    weather = lbl_802C9FC4[course][lbl_802CD2A0[course][GameKind.difficulty]].weatherType;
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 83.0f, 178.0f);
    CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
    CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
    DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    CurrentMenuSpritePtr->descriptor = 20;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
    CurrentMenuSpritePtr->alpha = 255;
    MenuFadeAlpha = 255;
}

// TODO: frame-only: PAD_STACK(16) gives the frame (13 wrong lines to 4), but the original has 8 bytes below
// white and 8 between its argument copy and the float conversion slot, and ours has the 16 above the copy.
// CopyMovieFrame, with white inside it, gave the copy above white and the load of white
// after MenuFadeInOutVar, like the original (17 wrong lines to 13).
void DrawMultiplayerCourseSelect(void) {
    u8 alpha = MenuTransitionOpacityR.a;
    PAD_STACK(16);

    CopyMovieFrame();
    WaveBGDraw();
    if (MenuTransitionState == 4) {
        MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
    }
    DrawMaskedFrameBufCopy(216, 88);
    MenuTransitionOpacityR.a = alpha;
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 2;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    CurrentMenuSpritePtr->descriptor = 65;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    DrawWeatherSelector();
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    CurrentMenuSpritePtr->descriptor = 20;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
    CurrentMenuSpritePtr->alpha = 255;
    MenuFadeAlpha = 255;
}

// TODO: frame-only, 0x28 bytes bigger (see DrawFreeRoamCourseSelect).
// The original has waves and weather at 0xC/0xE, 0x24 unexplained bytes, then white at 0x34 and its copy at 0x38.
// Tried: the movie block as a `static inline` with a GXColor parameter (with and without the if): same frame.
// CopyMovieFrame puts the copy above white, like the original (an inline's locals land in reverse order), and the
// waves/weather part as a second inline puts them at the bottom, like the original; the 0x24 bytes between are
// still missing, so that second inline was left out.
// Constant-argument sprite or header helpers add no slots.
void DrawExhibitionCourseSelect(void) {
    s16 weather;
    s16 waves;

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 5;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    CurrentMenuSpritePtr->descriptor = 65;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    CurrentMenuSpritePtr->descriptor = 41;
    CurrentMenuSpritePtr->color1 = 0x166782FF;
    CurrentMenuSpritePtr->color2 = 0xFFFFFFFF;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 330.0f, 91.0f);
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 83.0f, 178.0f);
    CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
    CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
    DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    MenuFadeAlpha = 255;
}

// TODO: ours inlines DrawExhibitionCourseSelectWeatherFadeIn, which the original calls (see
// DrawFreeRoamCourseSelectFadeIn).
void DrawExhibitionCourseSelectFadeIn(void) {
    s32 t;

    CopyMovieFrame();
    WaveBGDraw();
    DrawMaskedFrameBufCopy(216, 88);
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 5;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawExhibitionCourseSelectWeatherFadeIn();
    DrawCourseIcons();
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        lbl_80631CF8.progress = 0.1f * (10.0f - t);
        lbl_80631CF8.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 41;
    CurrentMenuSpritePtr->color1 = 0x166782FF;
    CurrentMenuSpritePtr->color2 = 0xFFFFFFFF;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 330.0f, 91.0f);
    MenuFadeAlpha = 255;
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes (one dead 4-byte object at the bottom of
// the frame; unlike DrawMaskedFrameBufCopy it has no integer size literals).
// `static inline void SetMenuFadeAlpha(s32 alpha)` called with MenuFadeInOutVar after DrawMenuHeaderRect(186)
// matches too (the copy of a global argument keeps a slot), but the same header breaks the matching
// DrawCharacterSelectFadeIn and DrawCharacterSelectFadeOut, whose conversion slots start at 0x8.
void DrawExhibitionCourseSelectFadeOut(void) {
    u8 alpha = MenuTransitionOpacityR.a;
    PAD_STACK(4);

    WaveBGDraw();
    MenuTransitionOpacityR.a = MenuTransitionOpacityR.a * MenuFadeInOutVar / 255;
    DrawMaskedFrameBufCopy(216, 88);
    MenuTransitionOpacityR.a = alpha;
    Setup2DRenderState();
    MenuFadeAlpha = 255;
    DrawMenuHeaderRect(186);
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    MenuFadeAlpha = 255;
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 5;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal < 60.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[lbl_80691708], 88.0f);
        lbl_80691708 += lbl_8069170A;
        lbl_80691708 = lbl_80691708 < 0 ? 0 : lbl_80691708;
        lbl_80691708 = lbl_80691708 > 19 ? 19 : lbl_80691708;
    }
    DrawExhibitionCourseSelectWeatherFadeOut();
    DrawCourseIcons();
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        lbl_80631CF8.progress = 0.1f * CharToCourseTransitionVal;
        lbl_80631CF8.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
        lbl_80631CF8.value = lbl_80631CF8.value < 0.1f ? 0.1f : lbl_80631CF8.value;
        CurrentMenuSpritePtr->alpha = 255.0f * lbl_80631CF8.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, lbl_80631CF8.progress, lbl_80631CF8.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
    MenuFadeAlpha = MenuFadeInOutVar;
    CurrentMenuSpritePtr->descriptor = 41;
    CurrentMenuSpritePtr->color1 = 0x166782FF;
    CurrentMenuSpritePtr->color2 = 0xFFFFFFFF;
    DrawSpriteDuotone(CurrentMenuSpritePtr, 330.0f, 91.0f);
    MenuFadeAlpha = 255;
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

// Turns the control stick into d-pad bits, and repeats a held direction in ButtonDownBitfield: after 20 frames,
// then every 5.
void UpdateButtonBitmasks(void) {
    static const u16 dirs[4] = { PAD_BUTTON_LEFT, PAD_BUTTON_RIGHT, PAD_BUTTON_DOWN, PAD_BUTTON_UP };
    s32 i;
    s32 j;

    for (i = 0; i < GameKind.numPlayers; i++) {
        if (PadStatus[i].stickX < -65) {
            ButtonPressedBitfield[i] |= PAD_BUTTON_LEFT;
        } else if (PadStatus[i].stickX > 65) {
            ButtonPressedBitfield[i] |= PAD_BUTTON_RIGHT;
        }
        if (PadStatus[i].stickY < -65) {
            ButtonPressedBitfield[i] |= PAD_BUTTON_DOWN;
        } else if (PadStatus[i].stickY > 65) {
            ButtonPressedBitfield[i] |= PAD_BUTTON_UP;
        }
        ButtonDownBitfield[i] = ButtonPressedBitfield[i] & ~PreviousButtonBitfield[i];
        for (j = 0; j < 4; j++) {
            if (ButtonPressedBitfield[i] & dirs[j]) {
                if (DirectionRepeatTimers[i][j] > 0) {
                    DirectionRepeatTimers[i][j]--;
                } else {
                    ButtonDownBitfield[i] |= dirs[j];
                    DirectionRepeatTimers[i][j] = 5;
                }
            } else {
                DirectionRepeatTimers[i][j] = 20;
            }
        }
    }
}

// TODO: frame-only: the original's frame is 8 bytes bigger, and the 8 bytes are at the bottom, below the two
// GXColor argument copies (0x10/0x14, ours 0x8/0xC). PAD_STACK(8) at the top, in the music blocks or in the
// OSPanic block puts them above the copies; a second GXColor local, a size local, inline helpers for
// the music track or the allocation did not help.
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

// Leaves the menus: frees the current menu and reports any heap memory that wasn't given back.
void CourseMenuEnd(void) {
    if (FrameBufCopy != NULL) {
        OSFree(FrameBufCopy);
        FrameBufCopy = NULL;
    }
    if (NextMenuSpritePtr != NULL) {
        FreeSprite(&NextMenuSpritePtr, -1);
    }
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
    CurrentMenu = 0;
    if (lbl_806917C8 - OSCheckHeap(MainHeap) != 0) {
        s32 free = OSCheckHeap(MainHeap);
        OSReport("**** Rory loves you -- (%d bytes)\n", lbl_806917C8 - free);
    }
    WaveBGEnd();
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

// Fades the course preview movie in (states 1 to 4) and out (5 to 9, or 10 to 12) through MenuTransitionOpacityR.a.
void MenuMovieFadeUpdate(void) {
    switch (MenuMovieState) {
    case 1:
        MenuMovieState = 3;
        MenuMovieFadeTimer = 20;
        break;
    case 10:
        MenuMovieFadeTimer = 5;
        MenuMovieState = 11;
        break;
    case 11:
        MenuMovieFadeTimer--;
        if (MenuMovieFadeTimer < 0) {
            MenuMovieFadeTimer = 0;
        }
        if (MenuMovieFadeTimer == 0) {
            MenuMovieState = 12;
        }
        break;
    case 2:
        MenuMovieFadeTimer--;
        if (MenuMovieFadeTimer < 0) {
            MenuMovieFadeTimer = 0;
        }
        if (MenuMovieFadeTimer == 0) {
            MenuMovieState = 3;
            MenuMovieFadeTimer = 20;
        }
        break;
    case 3:
        if (HasTHPMovieDecodedFrame()) {
            MenuMovieFadeTimer--;
            if (MenuMovieFadeTimer < 0) {
                MenuMovieFadeTimer = 0;
            }
            MenuTransitionOpacityR.a = (20 - MenuMovieFadeTimer) * 255 / 20;
            if (MenuMovieFadeTimer == 0) {
                MenuMovieState = 4;
            }
        }
        break;
    case 5:
        MenuMovieState = 7;
        MenuMovieFadeTimer = 20;
        break;
    case 6:
        MenuMovieState = 7;
        MenuMovieFadeTimer = 20 - MenuMovieFadeTimer;
        break;
    case 7:
        if (HasTHPMovieDecodedFrame()) {
            MenuMovieFadeTimer--;
            if (MenuMovieFadeTimer < 0) {
                MenuMovieFadeTimer = 0;
            }
            MenuTransitionOpacityR.a = MenuMovieFadeTimer * 255 / 20;
            if (MenuMovieFadeTimer == 0) {
                MenuMovieState = 9;
            }
        }
        break;
    case 8:
        MenuMovieFadeTimer--;
        if (MenuMovieFadeTimer < 0) {
            MenuMovieFadeTimer = 0;
        }
        if (MenuMovieFadeTimer == 0) {
            MenuMovieState = 9;
        }
        break;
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
            DrawCharacterCustomizeFadeOut();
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

// TODO: the original keeps the pooled .data base (CharacterStatBarValues) in r31 and the difficulty in r30, and its
// frame is 0x40 (ours 0x20): 0x18 bytes of unknown objects sit below its two conversion slots.
// Neither saved register is live across rand(), so something in the source may have been a call or an inline.
// Tried: a u32* points local (37 lines; diff is 35), direct ChampionshipCareerPoints[GameKind.difficulty] (worse), s32 idx, rewrite_search.
void PickChampionshipWeatherForecast(void) {
    s16 diff;
    u8(*forecasts)[8];
    u8 idx;

    diff = GameKind.difficulty;
    if (ChampionshipCareerPoints[diff] < 300) {
        forecasts = ChampionshipForecastsLow;
        idx = 64.0f * (ChampionshipCareerPoints[diff] / 300.0f);
    } else if (ChampionshipCareerPoints[diff] < 1000) {
        forecasts = ChampionshipForecastsMid;
        idx = 64.0f * ((ChampionshipCareerPoints[diff] - 300) / 700.0f);
    } else if (ChampionshipCareerPoints[diff] < 7000) {
        forecasts = ChampionshipForecastsHigh;
        if (ChampionshipCareerPoints[diff] >= 7000) {
            ChampionshipCareerPoints[diff] = 6999;
        }
        idx = 64.0f * ((ChampionshipCareerPoints[diff] - 1000) / 6000.0f);
    } else {
        forecasts = ChampionshipForecastsRandom;
        idx = rand() % 10;
    }
    lbl_80690AA8 = forecasts[idx];
}

// For each course and race, picks one of the course's weather variants whose weather is the forecast's.
// TODO: the original sign-extends race before the candidates memset and keeps it in a saved register (frame 0x58
// to our 0x50), and its n == 0 branch moves first unextended where ours keeps (s32)first in r22.
// Tried: the forecast pointer before the memset, indexing lbl_80690AA8[race] in the loop, candidates[n++],
// s32 pick, s32 n, no variant local.
void PickWeatherVariantPerCourse(void) {
    s16 first;
    s16 count;
    s16 race;
    s16 course;
    s16 pick;
    u8 n;
    s32 variant;
    u8 candidates[8];
    u8* p;
    u8* forecast;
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
    memset(lbl_80632A70, 0, sizeof(lbl_80632A70));
    for (course = 0; course < 10; course++) {
        for (race = 0; race < count; race++) {
            n = 0;
            memset(candidates, 0, sizeof(candidates));
            forecast = &lbl_80690AA8[race];
            p = candidates;
            for (i = first; i < first + count; i++) {
                if (*forecast == lbl_802C9FC4[course][i].weatherType) {
                    *p++ = i;
                    n++;
                }
            }
            if (n == 0 || n > count) {
                variant = first;
            } else {
                if (GameKind.kind == 1 || lbl_80691B50 != 0) {
                    pick = 0;
                } else {
                    pick = rand() % n;
                }
                variant = candidates[pick];
            }
            lbl_80632A70[course][race] = variant;
        }
    }
    for (course = 0; course < 10; course++) {
        // TODO: only a dead read gives the unrolled empty loop and its trailing branches, so this is probably
        // stripped debug code
        for (race = 0; race < count; race++) {
            lbl_80632A70[course][race];
        }
    }
}

void ResetChampionshipProgress(void) {
    s16 i;

    for (i = 0; i < 8; i++) {
        ChampionshipScore[i] = 0;
    }
    for (i = 1; i < 8; i++) {
        JetSkis[i].character = i;
        JetSkis[i].customColorIdx = 0;
        JetSkis[i].accelSpeed = 5;
        JetSkis[i].looseTight = 5;
    }
    for (i = 0; i < 8; i++) {
        lbl_80632B60[i] = 0;
    }
    lbl_80690FE4 = 1;
    WeatherOrRaceIndex = 0;
    lbl_80691864 = 0;
    for (i = 0; i < 10; i++) {
        CourseSelectStates[GameKind.difficulty].champCourseRaced[i] = 0;
        ChampionshipCourseRank[i] = -1;
        lbl_80631DFC[i] = -1;
    }
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes.
void GoToAudioSettingsMenu(void) {
    s32 i;

    PAD_STACK(8);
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
    lbl_806917D4 = 0;
    lbl_806917D8 = -1;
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

// TODO: frame-only: PAD_STACK(4) gives the frame size, but the argument copy of color is at 0xC in the original
// (ours 0x10), so the missing bytes are some 4-byte object, not padding at the end.
void AudioSettingsDraw(void) {
    GXColor color = { 255, 255, 255, 0 };
    s32 i;
    PAD_STACK(4);

    WaveBGDraw();
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 20;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 23.0f);
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    AudioSettingsComputeSpeakerLevels(SoundMode, AudioSettingsSpeakerLevels);
    color.a = MenuFadeAlpha;
    AudioVisualizerDraw(NULL, 124, 370, 516, 434, color, 0.0f, 0.0f, 0.0f, 0.0f);
    CurrentMenuSpritePtr->descriptor = 10;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 101.0f, 164.0f);
    AudioSettingsDrawSpeakers();
    for (i = 0; i < 6; i++) {
        if (i == RecordsTabSelectionMaybe) {
            CurrentMenuSpritePtr->color1 = 0x002F0DFF;
            CurrentMenuSpritePtr->color2 = 0xADFF55FF;
        } else {
            CurrentMenuSpritePtr->color1 = 0x002F55FF;
            CurrentMenuSpritePtr->color2 = 0x5F8AC5FF;
        }
        CurrentMenuSpritePtr->descriptor = AudioSettingsRowDescriptors[i];
        DrawSpriteDuotone(CurrentMenuSpritePtr, 170.0f, AudioSettingsRowY[i]);
    }
    AudioSettingsDrawValues();
    if (lbl_806917D2 == 0) {
        SaveConfirmPopupDraw(0);
    } else if (MemCardScreenActive != 0) {
        DrawSaveMenuScreen();
    }
}

// TODO: frame 8 bytes short (cause unknown, not TU-wide), and the volume of the track change cases is in r31 where ours
// uses r30 (both the string base in r31 and the ButtonDownBitfield address in r30 are dead there). Tried: rewrite_search,
// the open-track block as a static inline (in two or three places), and a block-scoped `volume` (all the same).
// The audio settings screen: the music test track, the music, sound effect and voice volumes, the sound mode and
// the default settings. The selected track plays while the screen is open; B asks to save changed settings.
void AudioSettingsUpdate(void) {
    u8 volume;

    AudioVisualizerUpdate();
    if (MenuTransitionState == 0) {
        MenuFadeInUpdate();
        return;
    }
    if (MenuTransitionState == 4) {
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
        SetStreamVolume(MenuFadeInOutVar * (MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127) / 255);
        return;
    }
    if (lbl_806917D4 == 0) {
        lbl_806917D4 = 1;
        volume = MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127;
        StreamOpen(GetMusicTrackFilePath(AudioSettTrackSelection), 0, 0, 0x70, volume, 48000);
        StreamActivate();
    }
    if (MenuTransitionState == 2) {
        if (lbl_806917D2 == 0) {
            SaveConfirmPopupUpdate();
            if (lbl_80691B00[0] == 0 || lbl_80691B00[0] == 1) {
                if (lbl_80691B00[0] == 1) {
                    lbl_806917D2 = 1;
                    setCardData(&MusicVolSetting, 0x26, 4);
                    setCardData(&SfxVolSetting, 0x2A, 4);
                    setCardData(&VoiceVolSetting, 0x2E, 4);
                    setCardData(&SoundMode, 0x32, 4);
                    UpdateMemCardSaveStateMachine();
                } else {
                    getCardData(&MusicVolSetting, 0x26, 4);
                    getCardData(&SfxVolSetting, 0x2A, 4);
                    getCardData(&VoiceVolSetting, 0x2E, 4);
                    SetSoundOutputMode(lbl_806917E0 + 127);
                    MenuTransitionState = 4;
                    LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
                }
            }
        } else {
            UpdateMemCardSaveStateMachine();
            if (MemCardScreenActive == 0) {
                MenuTransitionState = 4;
                LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
            }
        }
    } else if (MenuTransitionState == 5 || MenuTransitionState == 6) {
        NextMenu = BackMenu;
    } else {
        MenuArrowBlinkUpdate();
        if (ButtonDownBitfield[0] & PAD_BUTTON_A) {
            if (RecordsTabSelectionMaybe == 5) {
                MusicVolSetting = SfxVolSetting = VoiceVolSetting = 127;
                SetStreamVolume(MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127);
                SetSoundOutputMode(128);
                PlaySfx(24, 127, 64);
            }
        } else if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(23, 127, 64);
            lbl_8069173C = 1;
            MenuTransitionState = 2;
            if ((lbl_806917E4 != MusicVolSetting || lbl_806917E8 != SfxVolSetting || lbl_806917EC != VoiceVolSetting ||
                 lbl_806917F0 != SoundMode) &&
                IsCardSavingEnabled() == 1) {
                SaveConfirmPopupInit_800d97e8(0);
                lbl_806917D2 = 0;
            } else {
                MenuTransitionState = 4;
                LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
            }
        } else if (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
            SavedGameStateTimer = GameStateTimer;
            PlaySfx(146, 127, 64);
            if (ButtonDownBitfield[0] & PAD_BUTTON_UP) {
                RecordsTabSelectionMaybe--;
                RecordsTabSelectionMaybe = RecordsTabSelectionMaybe < 0 ? 5 : RecordsTabSelectionMaybe;
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_DOWN) {
                RecordsTabSelectionMaybe++;
                RecordsTabSelectionMaybe = RecordsTabSelectionMaybe >= 6 ? 0 : RecordsTabSelectionMaybe;
            }
        } else if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            SavedGameStateTimer = GameStateTimer;
            if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                switch (RecordsTabSelectionMaybe) {
                case 0:
                    AudioSettTrackSelection--;
                    if (AudioSettTrackSelection < 0) {
                        AudioSettTrackSelection = 48;
                    }
                    StreamDeactivate();
                    volume = MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127;
                    StreamOpen(GetMusicTrackFilePath(AudioSettTrackSelection), 0, 0, 0x70, volume, 48000);
                    StreamActivate();
                    break;
                case 1:
                    if (MusicVolSetting == 127) {
                        MusicVolSetting -= 20;
                    } else {
                        MusicVolSetting -= 10;
                    }
                    if (MusicVolSetting < 0) {
                        MusicVolSetting = 0;
                        PlaySfx(203, 127, 64);
                    }
                    SetStreamVolume(MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127);
                    break;
                case 3:
                    if (VoiceVolSetting == 127) {
                        VoiceVolSetting -= 20;
                    } else {
                        VoiceVolSetting -= 10;
                    }
                    if (VoiceVolSetting < 0) {
                        VoiceVolSetting = 0;
                        PlaySfx(203, 127, 64);
                    } else {
                        QueueVoiceSfx(0x800000C8, 0, 0, 0, 0, 5);
                    }
                    break;
                case 2:
                    if (SfxVolSetting == 127) {
                        SfxVolSetting -= 20;
                    } else {
                        SfxVolSetting -= 10;
                    }
                    if (SfxVolSetting < 0) {
                        SfxVolSetting = 0;
                        PlaySfx(203, 127, 64);
                    } else {
                        if (lbl_806917DC != -1 || SndFXCheck(lbl_806917DC) != -1) {
                            SndFXKeyOff(lbl_806917DC);
                            lbl_806917DC = -1;
                        }
                        lbl_806917DC = PlaySfx(175, 127, 64);
                    }
                    break;
                case 4:
                    if (SoundMode > 0) {
                        if (lbl_806917D8 != -1 || SndFXCheck(lbl_806917D8) != -1) {
                            SndFXKeyOff(lbl_806917D8);
                            lbl_806917D8 = -1;
                        }
                        SetSoundOutputMode(SoundMode - 1 + 127);
                        SndWriteFlag(0, SoundMode);
                        lbl_806917D8 = PlaySfx(197, 127, 255);
                    } else {
                        if (lbl_806917D8 != -1 || SndFXCheck(lbl_806917D8) != -1) {
                            SndFXKeyOff(lbl_806917D8);
                            lbl_806917D8 = -1;
                        }
                        SetSoundOutputMode(129);
                        SndWriteFlag(0, SoundMode);
                        lbl_806917D8 = PlaySfx(197, 127, 255);
                    }
                    break;
                case 5:
                    break;
                    }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                    switch (RecordsTabSelectionMaybe) {
                case 0:
                    AudioSettTrackSelection++;
                    if (AudioSettTrackSelection >= 49) {
                        AudioSettTrackSelection = 0;
                    }
                    StreamDeactivate();
                    volume = MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127;
                    StreamOpen(GetMusicTrackFilePath(AudioSettTrackSelection), 0, 0, 0x70, volume, 48000);
                    StreamActivate();
                    break;
                case 1:
                    MusicVolSetting += 10;
                    if (MusicVolSetting > 117) {
                        MusicVolSetting = 127;
                        PlaySfx(203, 127, 64);
                    }
                    SetStreamVolume(MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127);
                    break;
                case 3:
                    VoiceVolSetting += 10;
                    if (VoiceVolSetting > 117) {
                        VoiceVolSetting = 127;
                        PlaySfx(203, 127, 64);
                    } else {
                        QueueVoiceSfx(0x800000C8, 0, 0, 0, 0, 5);
                    }
                    break;
                case 2:
                    SfxVolSetting += 10;
                    if (SfxVolSetting > 117) {
                        SfxVolSetting = 127;
                        PlaySfx(203, 127, 64);
                    } else {
                        if (lbl_806917DC != -1 || SndFXCheck(lbl_806917DC) != -1) {
                            SndFXKeyOff(lbl_806917DC);
                            lbl_806917DC = -1;
                        }
                        lbl_806917DC = PlaySfx(175, 127, 64);
                    }
                    break;
                case 4:
                    if (SoundMode < 2) {
                        if (lbl_806917D8 != -1 || SndFXCheck(lbl_806917D8) != -1) {
                            SndFXKeyOff(lbl_806917D8);
                            lbl_806917D8 = -1;
                        }
                        SetSoundOutputMode(SoundMode + 1 + 127);
                        SndWriteFlag(0, SoundMode);
                        lbl_806917D8 = PlaySfx(197, 127, 255);
                    } else {
                        if (lbl_806917D8 != -1 || SndFXCheck(lbl_806917D8) != -1) {
                            SndFXKeyOff(lbl_806917D8);
                            lbl_806917D8 = -1;
                        }
                        SetSoundOutputMode(127);
                        SndWriteFlag(0, SoundMode);
                        lbl_806917D8 = PlaySfx(197, 127, 255);
                    }
                    break;
                case 5:
                    break;
                    }
            }
            SetMusicAndSfxVolume(MusicVolSetting, SfxVolSetting);
        }
    }
}

// TODO: the 0x18 bytes above `shake` are unexplained: inline temps and the locals tried go below it.
// The speaker icons of the audio settings, pulsing with the level of their channel: the center one in mono, left
// and right in stereo, and all of them in surround.
void AudioSettingsDrawSpeakers(void) {
    u8 _[0x18];
    s32 shake[4];
    s32 i;
    f32 level;

    for (i = 0; i < 4; i++) {
        level = AudioSettingsSpeakerLevels[i] / 127.0f;
        if (level >= 1.4f) {
            shake[i] = 1;
        } else {
            shake[i] = 0;
        }
        level = 2.0f - level;
        AudioSettingsSpeakerPulse[i] += 0.95f * (level - AudioSettingsSpeakerPulse[i]);
    }
    switch (SoundMode) {
    case 0:
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 279.0f, 85.0f, 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[2]),
                                 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[2]));
        if (shake[2] != 0) {
            ShakeWaveBGWater(320, 119, 34, 120);
        }
        break;
    case 1:
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 69.0f, 143.0f, 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[0]),
                                 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[0]));
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 491.0f, 143.0f, 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[1]),
                                 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[1]));
        if (shake[0] != 0) {
            ShakeWaveBGWater(109, 183, 40, 120);
        }
        if (shake[1] != 0) {
            ShakeWaveBGWater(531, 183, 40, 120);
        }
        break;
    case 2:
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 279.0f, 85.0f, 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[2]),
                                 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[2]));
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 69.0f, 143.0f, 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[0]),
                                 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[0]));
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 491.0f, 143.0f, 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[1]),
                                 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[1]));
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 30.0f, 350.0f, 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[3]),
                                 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[3]));
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 530.0f, 350.0f, 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[3]),
                                 1.85 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[3]));
        if (shake[2] != 0) {
            ShakeWaveBGWater(320, 119, 34, 120);
        }
        if (shake[0] != 0) {
            ShakeWaveBGWater(109, 183, 40, 120);
        }
        if (shake[1] != 0) {
            ShakeWaveBGWater(531, 183, 40, 120);
        }
        if (shake[3] != 0) {
            ShakeWaveBGWater(70, 390, 40, 120);
        }
        if (shake[3] != 0) {
            ShakeWaveBGWater(570, 390, 40, 120);
        }
        break;
    }
}

// The audio settings rows: the music track number, the three volume bars (0 to 127 shown as 12 segments) and the
// sound mode, with the selected row highlighted.
// TODO: buf[72] is sized from the frame.
void AudioSettingsDrawValues(void) {
    char buf[72];
    s32 i;
    s32 x;
    f32 level;

    SetFont(0);
    sprintf(buf, "%d", AudioSettTrackSelection + 1);
    DrawTextCenteredX(350, 194, RecordsTabSelectionMaybe == 0 ? 0xADFF55FF : 0x5F8AC5FF, buf);

    level = MusicVolSetting / 127.0f;
    if (RecordsTabSelectionMaybe == 1) {
        CurrentMenuSpritePtr->descriptor = 8;
    } else {
        CurrentMenuSpritePtr->descriptor = 9;
    }
    for (i = 0, x = 303; i < 12.0f * level; i++, x += 12) {
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, AudioSettingsVolumeBarY[0]);
    }
    CurrentMenuSpritePtr->descriptor = 7;
    for (; i < 12; i++, x += 12) {
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, AudioSettingsVolumeBarY[0]);
    }

    level = SfxVolSetting / 127.0f;
    if (RecordsTabSelectionMaybe == 2) {
        CurrentMenuSpritePtr->descriptor = 8;
    } else {
        CurrentMenuSpritePtr->descriptor = 9;
    }
    for (i = 0, x = 303; i < 12.0f * level; i++, x += 12) {
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, AudioSettingsVolumeBarY[1]);
    }
    CurrentMenuSpritePtr->descriptor = 7;
    for (; i < 12; i++, x += 12) {
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, AudioSettingsVolumeBarY[1]);
    }

    level = VoiceVolSetting / 127.0f;
    if (RecordsTabSelectionMaybe == 3) {
        CurrentMenuSpritePtr->descriptor = 8;
    } else {
        CurrentMenuSpritePtr->descriptor = 9;
    }
    for (i = 0, x = 303; i < 12.0f * level; i++, x += 12) {
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, AudioSettingsVolumeBarY[2]);
    }
    CurrentMenuSpritePtr->descriptor = 7;
    for (; i < 12; i++, x += 12) {
        DrawSpriteUntinted(CurrentMenuSpritePtr, x, AudioSettingsVolumeBarY[2]);
    }

    if (RecordsTabSelectionMaybe == 4) {
        CurrentMenuSpritePtr->color1 = 0xADFF55FF;
    } else {
        CurrentMenuSpritePtr->color1 = 0x5F8AC5FF;
    }
    CurrentMenuSpritePtr->descriptor = SoundModeDescriptors[SoundMode];
    DrawSpriteTinted(CurrentMenuSpritePtr, 332, 309);

    if (RecordsTabSelectionMaybe == 0) {
        CurrentMenuSpritePtr->color1 = 0xFFC800FF;
        CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
        CurrentMenuSpritePtr->descriptor = 3;
        DrawSpriteTinted(CurrentMenuSpritePtr, 304, 195);
        CurrentMenuSpritePtr->descriptor = 12;
        DrawSpriteTinted(CurrentMenuSpritePtr, 366, 195);
        CurrentMenuSpritePtr->alpha = 255;
    } else {
        CurrentMenuSpritePtr->color1 = 0x5F8AC5FF;
        CurrentMenuSpritePtr->descriptor = 3;
        DrawSpriteTinted(CurrentMenuSpritePtr, 304, 195);
        CurrentMenuSpritePtr->descriptor = 12;
        DrawSpriteTinted(CurrentMenuSpritePtr, 366, 195);
    }
    if (RecordsTabSelectionMaybe == 4) {
        CurrentMenuSpritePtr->color1 = 0xFFC800FF;
        CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
        CurrentMenuSpritePtr->descriptor = 3;
        DrawSpriteTinted(CurrentMenuSpritePtr, 304, 307);
        CurrentMenuSpritePtr->descriptor = 12;
        DrawSpriteTinted(CurrentMenuSpritePtr, 420, 307);
        CurrentMenuSpritePtr->alpha = 255;
    } else {
        CurrentMenuSpritePtr->color1 = 0x5F8AC5FF;
        CurrentMenuSpritePtr->descriptor = 3;
        DrawSpriteTinted(CurrentMenuSpritePtr, 304, 307);
        CurrentMenuSpritePtr->descriptor = 12;
        DrawSpriteTinted(CurrentMenuSpritePtr, 420, 307);
    }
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

// TODO: registers only, and the order of the setup before the loop. int locals for the two flags give the original's
// loads and extsb order (s8 locals delay the second extsb, s32 is worse), but the original puts the second extsb in r5
// and every long-lived value one register up. Tried: declaration orders, only one flag as a local, no state local.
s32 RecordsCycleCourse(s16 dir) {
    CourseSelectDifficultyState* state;
    s16 start;
    s16 course;
    s32 tries;
    int inMode;
    int inDifficulty;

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
        inMode = CourseInMode[course];
        inDifficulty = CourseInDifficulty[course];
        if (inMode == 1 && inDifficulty == 1) {
            return 1;
        }
        if (tries > 8) {
            return 0;
        }
        tries++;
    }
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes.
void GoToRecordsMenu(void) {
    CourseSelectDifficultyState* state;
    PAD_STACK(8);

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

// Up and down pick the records tab (time attack or stunt, by difficulty), left and right the course.
void RecordsMenuUpdate(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];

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
        NextMenu = BackMenu;
    } else if (MenuTransitionState == 6) {
        NextMenu = BackMenu;
    } else {
        MenuArrowBlinkUpdate();
        if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(0x17, 0x7F, 0x40);
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 2;
            LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
            return;
        }
        if (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
            SavedGameStateTimer = GameStateTimer;
            PlaySfx(0x92, 0x7F, 0x40);
            lbl_8069171E = 1;
            MenuArrowBlinkAlpha = 235;
            MenuArrowBlinkFadingOut = 0;
            MenuArrowTransparencyVal = 0.0f;
            if (ButtonDownBitfield[0] & PAD_BUTTON_UP) {
                RecordsTabSelectionMaybe--;
                RecordsTabSelectionMaybe = RecordsTabSelectionMaybe < 0 ? 5 : RecordsTabSelectionMaybe;
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_DOWN) {
                RecordsTabSelectionMaybe++;
                RecordsTabSelectionMaybe = RecordsTabSelectionMaybe > 5 ? 0 : RecordsTabSelectionMaybe;
            }
            if (RecordsTabSelectionMaybe < 3) {
                RecordsDifficulty = RecordsTabSelectionMaybe;
                CourseSelectStates[RecordsTabSelectionMaybe].courseSelection = 0;
                RecordsSetupCourseListMaybe();
                lbl_8069171E = 1;
            } else {
                RecordsDifficulty = RecordsTabSelectionMaybe - 3;
                CourseSelectStates[RecordsDifficulty].courseSelection = 0;
                RecordsSetupCourseListMaybe();
                lbl_8069171E = 1;
            }
            state = &CourseSelectStates[RecordsDifficulty];
            lbl_80631AC8[state->courseSelection].state = 2;
            lbl_80631AC8[state->courseSelection].value = 0.75f;
            MenuItemsHighlightInit(&lbl_80631CF8, 1, state->courseSelection);
            lbl_80631CF8.unk16 = state->courseSelection;
        }
        if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            lbl_8069171E = 1;
            SavedGameStateTimer = GameStateTimer;
            if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                if (RecordsCycleCourse(-1) != 0) {
                    lbl_8069171E = 1;
                    PlaySfx(0x1A, 0x7F, 0x40);
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                if (RecordsCycleCourse(1) != 0) {
                    lbl_8069171E = 1;
                    PlaySfx(0x1A, 0x7F, 0x40);
                }
            }
        }
        MenuItemsHighlightUpdate(lbl_80631AC8, 10, state->courseSelection, -1);
    }
}

// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes.
// The course icons of the records screen: the unselected and locked ones first, then the selected one.
void RecordsDrawCourseList(void) {
    s32 i;
    s32 n;
    PAD_STACK(4);

    CurrentMenuSpritePtr->alpha = 120;
    for (i = n = 0; i < 10 && n < NumUnlockedCoursesMaybe; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (CourseInDifficulty[CourseMenuOrder[i]] == 0) {
                CurrentMenuSpritePtr->alpha = 255;
                CurrentMenuSpritePtr->descriptor = 16;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, 0.0f, lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = 21;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, 0.0f, lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->alpha = 120;
            } else if (lbl_80631AC8[i].state != 0) {
                CurrentMenuSpritePtr->descriptor = 16;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = RecordsCourseIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
            }
            n++;
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    for (i = n = 0; i < 10 && n < NumUnlockedCoursesMaybe; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (lbl_80631AC8[i].state == 0) {
                CurrentMenuSpritePtr->descriptor = 16;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = RecordsCourseIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, lbl_80631AC8[i].progress,
                                        lbl_80631AC8[i].value);
                if (lbl_80631AC8[i].shakeWaterPending != 0 || lbl_8069171E != 0) {
                    ShakeWaveBGWater(RecordsCourseIconX[n] + 25, 180, 25, 120);
                    lbl_80631AC8[i].shakeWaterPending = 0;
                    lbl_8069171E = 0;
                }
            }
            n++;
        }
    }
}

// The arrow and the title of the selected course of the records screen, animated like CourseSelectDrawCourseTitle.
void RecordsDrawCourseTitle(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];
    f32 t;

    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    CurrentMenuSpritePtr->descriptor = 43;
    DrawSpriteTinted(CurrentMenuSpritePtr, 227, 101);
    CurrentMenuSpritePtr->alpha = 255;
    switch (lbl_80631CF8.state) {
    case 0:
        if (lbl_80631CF8.unk16 != state->courseSelection) {
            lbl_80631CF8.state = 1;
            lbl_80631CF8.speed = 0.2f;
        }
        break;
    case 1:
        lbl_80631CF8.progress += lbl_80631CF8.speed;
        lbl_80631CF8.progress = lbl_80631CF8.progress > 1.0f ? 1.0f : lbl_80631CF8.progress;
        if (1.0f == lbl_80631CF8.progress) {
            lbl_80631CF8.state = 3;
            lbl_80631CF8.unk16 = state->courseSelection;
        }
        lbl_80631CF8.value = (1.0f - lbl_80631CF8.progress) + 0.8f * lbl_80631CF8.progress;
        break;
    case 2:
        lbl_80631CF8.value = 0.75f;
        lbl_80631CF8.state = 3;
        break;
    case 3:
        lbl_80631CF8.progress -= lbl_80631CF8.speed;
        lbl_80631CF8.progress = lbl_80631CF8.progress < 0.0f ? 0.0f : lbl_80631CF8.progress;
        if (0.0f == lbl_80631CF8.progress) {
            WaveBG_AddRippleRect(259, 104, 230, 40, 100);
            lbl_80631CF8.state = 0;
            lbl_80631CF8.value = 1.0f;
        } else if (lbl_80631CF8.progress >= 0.25f) {
            t = 1.818f * (lbl_80631CF8.progress - 0.2f);
            lbl_80631CF8.value = 1.1f * (1.0f - t) + 0.85f * t;
        } else {
            t = 1.818f * (lbl_80631CF8.progress - 0.2f);
            lbl_80631CF8.value = (1.0f - t) + 1.1f * t;
        }
        break;
    }
    CurrentMenuSpritePtr->descriptor = RecordsCourseTitleSpriteDescriptors[lbl_80631CF8.unk16];
    if (lbl_80631CF8.state != 0) {
        CurrentMenuSpritePtr->alpha = 255.0f - 255.0f * lbl_80631CF8.progress;
    }
    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 259, 84, lbl_80631CF8.progress, lbl_80631CF8.value);
    CurrentMenuSpritePtr->alpha = 255;
}

// The three best times of the selected course and difficulty, then the best lap: character, initials, time, place and weather.
// TODO: frame-only, 8 bytes short, cause unknown (not TU-wide: other GPR-saving functions of this TU match).
// The hard best lap tests the first course's record for "no record" (BestLapRecordsHard[0]) and draws sprite 29 under the character, as in the original.
void RecordsDrawTimeAttack(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];
    char str[64]; // unused, needed for the stack frame size
    s8 glyphs[64]; // unused, needed for the stack frame size
    s16 i;
    s16 weather;
    s16 hasRecord;

    SetFont(0);
    for (i = 0; i < 3; i++) {
        hasRecord = 1;
        switch (RecordsDifficulty) {
        case 0:
            if (BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][i].character == -1) {
                CurrentMenuSpritePtr->descriptor = 29;
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, "---");
                DrawRaceTime(445, RecordsRowTextY[i], BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][i].timeMs, -1, 0);
                hasRecord = 0;
            } else {
                CurrentMenuSpritePtr->descriptor = RecordsCharacterDescriptors[BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][i].character];
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][i].name);
                DrawRaceTime(445, RecordsRowTextY[i], BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][i].timeMs, -1, 0);
                weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                      [(s16)BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][i].weather]
                                          .weatherType;
            }
            break;
        case 1:
            if (BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][i].character == -1) {
                CurrentMenuSpritePtr->descriptor = 29;
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, "---");
                DrawRaceTime(445, RecordsRowTextY[i], BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][i].timeMs, -1, 0);
                hasRecord = 0;
            } else {
                CurrentMenuSpritePtr->descriptor = RecordsCharacterDescriptors[BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][i].character];
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][i].name);
                DrawRaceTime(445, RecordsRowTextY[i], BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][i].timeMs, -1, 0);
                weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                      [(s16)BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][i].weather]
                                          .weatherType;
            }
            break;
        case 2:
            if (BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][i].character == -1) {
                CurrentMenuSpritePtr->descriptor = 29;
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, "---");
                DrawRaceTime(445, RecordsRowTextY[i], BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][i].timeMs, -1, 0);
                hasRecord = 0;
            } else {
                CurrentMenuSpritePtr->descriptor = RecordsCharacterDescriptors[BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][i].character];
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][i].name);
                DrawRaceTime(445, RecordsRowTextY[i], BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][i].timeMs, -1, 0);
                weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                      [(s16)BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][i].weather]
                                          .weatherType;
            }
            break;
        }
        CurrentMenuSpritePtr->color1 = 0xADFF55FF;
        CurrentMenuSpritePtr->descriptor = RecordsPlaceDescriptors[i];
        DrawSpriteUntinted(CurrentMenuSpritePtr, 158.0f, RecordsPlaceY[i]);
        if (hasRecord) {
            CurrentMenuSpritePtr->descriptor = RecordsWeatherDescriptors[weather];
            DrawSpriteUntinted(CurrentMenuSpritePtr, 548.0f, RecordsRowTextY[i]);
        }
    }
    hasRecord = 1;
    switch (RecordsDifficulty) {
    case 0:
        if (BestLapRecordsNormal[CourseMenuOrder[state->courseSelection]].character == -1) {
            CurrentMenuSpritePtr->descriptor = 29;
            DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
            DrawText(391, RecordsRowTextY[i], -1, "---");
            DrawRaceTime(445, RecordsRowTextY[i], BestLapRecordsNormal[CourseMenuOrder[state->courseSelection]].timeMs, -1, 0);
            hasRecord = 0;
        } else {
            CurrentMenuSpritePtr->descriptor = RecordsCharacterDescriptors[BestLapRecordsNormal[CourseMenuOrder[state->courseSelection]].character];
            DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
            DrawText(391, RecordsRowTextY[i], -1, BestLapRecordsNormal[CourseMenuOrder[state->courseSelection]].name);
            DrawRaceTime(445, RecordsRowTextY[i], BestLapRecordsNormal[CourseMenuOrder[state->courseSelection]].timeMs, -1, 0);
            weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                  [(s16)BestLapRecordsNormal[CourseMenuOrder[state->courseSelection]].weather]
                                      .weatherType;
        }
        break;
    case 1:
        if (BestLapRecordsHard[0].character == -1) {
            CurrentMenuSpritePtr->descriptor = 29;
            DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
            DrawText(391, RecordsRowTextY[i], -1, "---");
            DrawRaceTime(445, RecordsRowTextY[i], BestLapRecordsHard[CourseMenuOrder[state->courseSelection]].timeMs, -1, 0);
            hasRecord = 0;
        } else {
        CurrentMenuSpritePtr->descriptor = 29;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
            CurrentMenuSpritePtr->descriptor = RecordsCharacterDescriptors[BestLapRecordsHard[CourseMenuOrder[state->courseSelection]].character];
            DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
            DrawText(391, RecordsRowTextY[i], -1, BestLapRecordsHard[CourseMenuOrder[state->courseSelection]].name);
            DrawRaceTime(445, RecordsRowTextY[i], BestLapRecordsHard[CourseMenuOrder[state->courseSelection]].timeMs, -1, 0);
            weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                  [(s16)BestLapRecordsHard[CourseMenuOrder[state->courseSelection]].weather]
                                      .weatherType;
        }
        break;
    case 2:
        if (BestLapRecordsExpert[CourseMenuOrder[state->courseSelection]].character == -1) {
            CurrentMenuSpritePtr->descriptor = 29;
            DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
            DrawText(391, RecordsRowTextY[i], -1, "---");
            DrawRaceTime(445, RecordsRowTextY[i], BestLapRecordsExpert[CourseMenuOrder[state->courseSelection]].timeMs, -1, 0);
            hasRecord = 0;
        } else {
            CurrentMenuSpritePtr->descriptor = RecordsCharacterDescriptors[BestLapRecordsExpert[CourseMenuOrder[state->courseSelection]].character];
            DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
            DrawText(391, RecordsRowTextY[i], -1, BestLapRecordsExpert[CourseMenuOrder[state->courseSelection]].name);
            DrawRaceTime(445, RecordsRowTextY[i], BestLapRecordsExpert[CourseMenuOrder[state->courseSelection]].timeMs, -1, 0);
            weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                  [(s16)BestLapRecordsExpert[CourseMenuOrder[state->courseSelection]].weather]
                                      .weatherType;
        }
        break;
    }
    if (hasRecord) {
        CurrentMenuSpritePtr->descriptor = RecordsWeatherDescriptors[weather];
        DrawSpriteUntinted(CurrentMenuSpritePtr, 548.0f, RecordsRowTextY[i]);
    }
}

// TODO: frame-only, 0x28 bytes short (both the 8 and the 0x20 are unexplained).
// The three best stunt scores of the selected course and difficulty: character, initials, score, place and weather.
void RecordsDrawStuntScores(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];
    char str[64];
    s8 glyphs[64];
    s16 i;
    s16 weather;
    s16 hasRecord;
    s16 width;

    SetFont(0);
    for (i = 0; i < 3; i++) {
        hasRecord = 1;
        switch (RecordsDifficulty) {
        case 0:
            if (StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][i].character == -1) {
                CurrentMenuSpritePtr->descriptor = 29;
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, "---");
                DrawText(445, RecordsRowTextY[i], -1, "-pts");
                hasRecord = 0;
            } else {
                CurrentMenuSpritePtr->descriptor =
                    RecordsCharacterDescriptors[StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][i].character];
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][i].name);
                sprintf(str, "%d", StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][i].timeMs);
                DrawText(445, RecordsRowTextY[i], -1, str);
                ConvertStringToGlyphs(str, glyphs, 8);
                width = GetGlyphStringWidth(glyphs) + 5;
                CurrentMenuSpritePtr->descriptor = 32;
                DrawSpriteUntinted(CurrentMenuSpritePtr, width + 445, RecordsRowTextY[i]);
                weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                      [(s16)StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][i].weather]
                                          .weatherType;
            }
            break;
        case 1:
            if (StuntRecordsHard[CourseMenuOrder[state->courseSelection]][i].character == -1) {
                CurrentMenuSpritePtr->descriptor = 29;
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, "---");
                DrawText(445, RecordsRowTextY[i], -1, "-pts");
                hasRecord = 0;
            } else {
                CurrentMenuSpritePtr->descriptor =
                    RecordsCharacterDescriptors[StuntRecordsHard[CourseMenuOrder[state->courseSelection]][i].character];
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, StuntRecordsHard[CourseMenuOrder[state->courseSelection]][i].name);
                sprintf(str, "%d", StuntRecordsHard[CourseMenuOrder[state->courseSelection]][i].timeMs);
                DrawText(445, RecordsRowTextY[i], -1, str);
                ConvertStringToGlyphs(str, glyphs, 8);
                width = GetGlyphStringWidth(glyphs) + 5;
                CurrentMenuSpritePtr->descriptor = 32;
                DrawSpriteUntinted(CurrentMenuSpritePtr, width + 445, RecordsRowTextY[i]);
                weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                      [(s16)StuntRecordsHard[CourseMenuOrder[state->courseSelection]][i].weather]
                                          .weatherType;
            }
            break;
        case 2:
            if (StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][i].character == -1) {
                CurrentMenuSpritePtr->descriptor = 29;
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, "---");
                DrawText(445, RecordsRowTextY[i], -1, "-pts");
                hasRecord = 0;
            } else {
                CurrentMenuSpritePtr->descriptor =
                    RecordsCharacterDescriptors[StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][i].character];
                DrawSpriteUntinted(CurrentMenuSpritePtr, 210.0f, RecordsRowCharacterY[i]);
                DrawText(391, RecordsRowTextY[i], -1, StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][i].name);
                sprintf(str, "%d", StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][i].timeMs);
                DrawText(445, RecordsRowTextY[i], -1, str);
                ConvertStringToGlyphs(str, glyphs, 8);
                width = GetGlyphStringWidth(glyphs) + 5;
                CurrentMenuSpritePtr->descriptor = 32;
                DrawSpriteUntinted(CurrentMenuSpritePtr, width + 445, RecordsRowTextY[i]);
                weather = lbl_802C9FC4[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                      [(s16)StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][i].weather]
                                          .weatherType;
            }
            break;
        }
        CurrentMenuSpritePtr->color1 = 0xADFF55FF;
        CurrentMenuSpritePtr->descriptor = RecordsPlaceDescriptors[i];
        DrawSpriteTinted(CurrentMenuSpritePtr, 158, RecordsPlaceY[i]);
        if (hasRecord) {
            CurrentMenuSpritePtr->descriptor = RecordsWeatherDescriptors[weather];
            DrawSpriteUntinted(CurrentMenuSpritePtr, 548.0f, RecordsRowTextY[i]);
        }
    }
}

// TODO: frame-only: PAD_STACK stands in for 0x50 unexplained frame bytes, below the conversion slot (an inlined
// helper with a buffer?). Every placement of the padding matches, and so does an unused `char str[80]`;
// `char str[64]` like the other records functions' leftovers is 0x10 short.
void RecordsMenuDraw(void) {
    s16 i;
    PAD_STACK(0x50);

    WaveBGDraw();
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 3;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 49;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 23.0f);
    CurrentMenuSpritePtr->color1 = 0xAEFF55FF;
    CurrentMenuSpritePtr->descriptor = 47;
    DrawSpriteTinted(CurrentMenuSpritePtr, 27, 134);
    CurrentMenuSpritePtr->descriptor = 46;
    DrawSpriteTinted(CurrentMenuSpritePtr, 27, 279);
    if (RecordsTabSelectionMaybe < 3) {
        CurrentMenuSpritePtr->color1 = 0xADFF55FF;
        CurrentMenuSpritePtr->descriptor = 10;
        DrawSpriteTinted(CurrentMenuSpritePtr, 171, 203);
        CurrentMenuSpritePtr->descriptor = 8;
        DrawSpriteTinted(CurrentMenuSpritePtr, 171, 363);
        CurrentMenuSpritePtr->descriptor = 42;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 164.0f, 228.0f);
        DrawSpriteUntinted(CurrentMenuSpritePtr, 164.0f, 388.0f);
    } else {
        CurrentMenuSpritePtr->color1 = 0xADFF55FF;
        CurrentMenuSpritePtr->descriptor = 9;
        DrawSpriteTinted(CurrentMenuSpritePtr, 171, 202);
        CurrentMenuSpritePtr->descriptor = 42;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 164.0f, 228.0f);
    }
    RecordsDrawCourseList();
    RecordsDrawCourseTitle();
    for (i = 0; i < 6; i++) {
        if (i == RecordsTabSelectionMaybe) {
            CurrentMenuSpritePtr->color1 = 0xADFF55FF;
        } else {
            CurrentMenuSpritePtr->color1 = 0x0069B3FF;
        }
        CurrentMenuSpritePtr->descriptor = 26;
        DrawSpriteTinted(CurrentMenuSpritePtr, 51, RecordsTabY[i]);
        if (i < 3) {
            CurrentMenuSpritePtr->descriptor = RecordsTabDescriptors[i];
        } else {
            CurrentMenuSpritePtr->descriptor = RecordsTabDescriptors[i - 3];
        }
        if (i == RecordsTabSelectionMaybe) {
            DrawSpriteUntinted(CurrentMenuSpritePtr, 51.0f, RecordsTabY[i]);
        } else {
            CurrentMenuSpritePtr->color1 = 0x73ABFFFF;
            DrawSpriteTinted(CurrentMenuSpritePtr, 51, RecordsTabY[i]);
        }
    }
    if (RecordsTabSelectionMaybe < 3) {
        RecordsDrawTimeAttack();
    } else {
        RecordsDrawStuntScores();
    }
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    CurrentMenuSpritePtr->descriptor = 48;
    DrawSpriteTinted(CurrentMenuSpritePtr, 84, RecordsTabArrowY[RecordsTabSelectionMaybe]);
    CurrentMenuSpritePtr->alpha = 255;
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

// RecordsTabSelectionMaybe is the rumble test here: 0 off, 1 to 5 the test's rounds.
// TODO: the .data string offsets.
void RumbleFeatureUpdate(void) {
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
        if (lbl_80691800 == 0) {
            SaveConfirmPopupUpdate();
            if (lbl_80691B00[0] == 0 || lbl_80691B00[0] == 1) {
                if (lbl_80691B00[0] == 1) {
                    lbl_80691800 = 1;
                    setCardData(&RumbleEnabledMaybe, 0x3332, 4);
                    UpdateMemCardSaveStateMachine();
                } else {
                    RumbleEnabledMaybe = lbl_806917FC;
                    MenuTransitionState = 4;
                    WentForwardBackwardInMenus = 1;
                    LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
                }
            }
        } else {
            UpdateMemCardSaveStateMachine();
            if (MemCardScreenActive == 0) {
                MenuTransitionState = 4;
                WentForwardBackwardInMenus = 1;
                LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
            }
        }
    } else if (MenuTransitionState == 5) {
        NextMenu = BackMenu;
    } else if (MenuTransitionState == 6) {
        NextMenu = BackMenu;
    } else {
        MenuArrowBlinkUpdate();
        if (ButtonDownBitfield[0] & PAD_BUTTON_A) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (RumbleEnabledMaybe != 0) {
                RecordsTabSelectionMaybe = 1;
            }
        } else if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(0x17, 0x7F, 0x40);
            RecordsTabSelectionMaybe = 0;
            StopAllRumble();
            if (lbl_806917FC != RumbleEnabledMaybe && IsCardSavingEnabled() == 1) {
                SaveConfirmPopupInit_800d97e8(0);
                lbl_80691800 = 0;
                MenuTransitionState = 2;
                WentForwardBackwardInMenus = 2;
            } else {
                MenuTransitionState = 4;
                WentForwardBackwardInMenus = 2;
                LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
            }
            return;
        }
        if (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
            lbl_8069171E = 1;
            SavedGameStateTimer = GameStateTimer;
            if ((ButtonDownBitfield[0] & PAD_BUTTON_DOWN) && RumbleEnabledMaybe == 1) {
                PlaySfx(0x92, 0x7F, 0x40);
                RecordsTabSelectionMaybe = 0;
                RumbleEnabledMaybe = 0;
                StopAllRumble();
            } else if ((ButtonDownBitfield[0] & PAD_BUTTON_UP) && RumbleEnabledMaybe == 0) {
                PlaySfx(0x92, 0x7F, 0x40);
                RumbleEnabledMaybe = 1;
            }
        }
    }
}

// The controller shakes on screen (and rumbles) during the test, more strongly while rumble is on.
// TODO: frame-only: PAD_STACK stands in for 0x10 unexplained frame bytes at the bottom of the frame.
// A ternary for shake, an if for the clamps and an f32 shake don't explain them.
void RumbleFeatureDraw(void) {
    s32 shake;
    PAD_STACK(16);

    WaveBGDraw();
    Setup2DRenderState();
    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);
    CurrentMenuSpritePtr->descriptor = 6;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 23.0f);
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (RecordsTabSelectionMaybe == 0) {
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 77.0f, 148.0f);
    } else {
        if (RumbleEnabledMaybe != 0) {
            RumbleMenuFloat += 0.5f;
            RumbleMenuFloat = RumbleMenuFloat > 5.0f ? 5.0f : RumbleMenuFloat;
        } else {
            RumbleMenuFloat -= 2.0f;
            RumbleMenuFloat = RumbleMenuFloat < 0.0f ? 0.0f : RumbleMenuFloat;
        }
        if (lbl_80691804 < 32) {
            shake = RumbleMenuFloat * sinf(70.0f * GameStateTimer);
        } else {
            shake = 0;
        }
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteUntinted(CurrentMenuSpritePtr, shake + 77, 148.0f);
        if (shake != 0 && lbl_80691804 < 32) {
            AddRumble(0, 256, 32);
            if (!(GameStateFrameCounter & 7)) {
                WaveBG_AddRippleFromTexture(shake * 5 + 77, 148, 246, 185, 100, &lbl_80631E60);
            }
        }
    }
    CurrentMenuSpritePtr->descriptor = 3;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 356.0f, 156.0f);
    if (RumbleEnabledMaybe != 0) {
        CurrentMenuSpritePtr->color1 =
            ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
            ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
            ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        CurrentMenuSpritePtr->descriptor = 5;
        DrawSpriteTinted(CurrentMenuSpritePtr, 356, 248);
        CurrentMenuSpritePtr->color1 = 0x808080FF;
        CurrentMenuSpritePtr->descriptor = 4;
        DrawSpriteTinted(CurrentMenuSpritePtr, 356, 288);
    } else {
        CurrentMenuSpritePtr->color1 = 0x808080FF;
        CurrentMenuSpritePtr->descriptor = 5;
        DrawSpriteTinted(CurrentMenuSpritePtr, 356, 248);
        CurrentMenuSpritePtr->color1 =
            ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
            ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
            ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
        CurrentMenuSpritePtr->descriptor = 4;
        DrawSpriteTinted(CurrentMenuSpritePtr, 356, 288);
    }
    if (RecordsTabSelectionMaybe > 0) {
        lbl_80691804 = (lbl_80691804 + 1) & 63;
        if (lbl_80691804 == 63) {
            RecordsTabSelectionMaybe++;
            if (RecordsTabSelectionMaybe > 5) {
                StopAllRumble();
                RecordsTabSelectionMaybe = 0;
            }
        }
    } else {
        lbl_80691804 = 0;
    }
    if (lbl_80691800 == 0) {
        SaveConfirmPopupDraw(1);
    } else if (MemCardScreenActive != 0) {
        DrawSaveMenuScreen();
    }
}

void GoToPasswordMenu(void) {
    PasswordEntryInit();
    BackMenu = 0;
}

// TODO: frame-only: PAD_STACK stands in for 0x10 unexplained frame bytes.
// Tried for the frame: an inline helper for the forecast table pick, and one for the whole championship branch.
void ExitPasswordMenu(void) {
    u8(*forecasts)[8];
    PAD_STACK(16);

    PasswordEntryEnd();
    if (PasswordAcceptedOrDolphinMode != 0) {
        GameKind.numPlayers = 1;
        GameKind.numCharacters = lbl_80691B5A == 0x40 ? 8 : 1;
        GameKind.maxBuoyMisses = 5;
        GameKind.numLaps = 3;
        GameKind.unk10 = 0;
        GameKind.kind = lbl_80691B5A == 0x40 ? 0 : lbl_80691B5A == 0x80 ? 1 : lbl_80691B5A == 0xC0 ? 2 : 4;
        GameKind.difficulty = lbl_80691B58 == 0x10 ? 0 : lbl_80691B58 == 0x20 ? 1 : 2;
        GameKind.course = lbl_80691B5A == 0x40 ? 0 : lbl_80691B56;
        if (GameKind.kind == 1) {
            GameKind.weather = GetWeatherIndexForDifficulty(GameKind.difficulty, lbl_80691B54);
        } else if (GameKind.kind == 2) {
            GameKind.weather = lbl_802CD2A0[GameKind.course][GameKind.difficulty];
        } else if (GameKind.kind == 4) {
            GameKind.weather = 20;
        } else {
            ResetChampionshipProgress();
            forecasts = lbl_80691B54 < 64    ? ChampionshipForecastsLow
                        : lbl_80691B54 < 128 ? ChampionshipForecastsMid
                                             : ChampionshipForecastsHigh;
            lbl_80690AA8 = forecasts[lbl_80691B54 % 64];
            PickWeatherVariantPerCourse();
        }
    }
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
