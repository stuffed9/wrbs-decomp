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
#include <wr/debugprint.h>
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
extern s16 PasswordScreenActive;
extern s16 PasswordAcceptedOrDolphinMode;
extern JetSki JetSkis[];
extern s32 RumbleEnabledMaybe;
extern s16 WeatherOrRaceIndex;
extern s16 MultiplayerActiveControllerBitfield;
extern s32 MultiplayerPortDroppedOut[4];
extern CourseFiles CourseVariantFiles[10][21];
extern s16 IsExhibition;
extern s16 NumCoursesForMode;
extern s16 StuntCourseVariants[10][3];
extern s16 CourseVariantPerRace[10][8];
extern u8* WeatherForecast;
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
extern s16 MenuExitDelay;
extern f32 CharToCourseTransitionVal;
extern s16 SubmenuSelection;
extern s16 SubmenuItemCount;
extern s8 MainMenuSubmenuItemEnabled[8];
extern s16 MultiplayerCharSelectPlayerState[4];
extern s16 ChampionshipPodiumFinishes[3];
extern s16 NumUnlockedCoursesMaybe;
extern u8 MenuMusicTrackIdMaybe;
extern SND_VOICEID AudioSettingsSoundModeVoice;
extern SND_VOICEID AudioSettingsSfxVolVoice;
extern s32 MusicVolSetting;
extern s32 SfxVolSetting;
extern s32 VoiceVolSetting;
extern s32 SoundMode;
extern s32 MusicVolOnEntry;
extern s32 SfxVolOnEntry;
extern s32 VoiceVolOnEntry;
extern s32 SoundModeOnEntry;
extern s32 SoundModeToRestore;
extern s32 AudioSettingsStreamStarted;
extern s16 AudioSettingsSaveConfirmed;
extern u8 AudioSettingsSpeakerLevels[4];
extern s8 AudioSettTrackSelection;
extern s32 PlayerPadChan[4];
extern u32 GameStateFrameCounter;
extern s16 MultiplayerCharSelectCountdownActive;
extern s16 MultiplayerReadyArrowFrame[4];
extern u32 ChampionshipCareerPoints[4];
extern s16 VersusStuntMode;
extern s16 CharCourseSlideTransition;
extern s32 CourseMenuHeapFree;
extern s32 lbl_80690FE8;
extern void* FrameBufCopy;
extern u8 SoundTestCheatEnabled;
extern s16 CharSelectCursor;
extern u8 MenuJetSkiAlpha;
extern s32 CharSelectMusicDelay;
extern s8 SmthTopSpeedPoints[5];
extern s16 MainMenuSubmenuSlideX;
extern s16 MainMenuSubmenuFadeAlpha;
extern s16 MainMenuEmblemAlpha;
extern s16 GhostIconBobFrame;
extern s8 MultiplayerPickedCharacter[4];
extern s16 MenuEnteredFromPause;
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
extern const CharacterVoices CharacterVoiceSfx[];
extern s32 ChampionshipScore[8];
extern s32 ChampionshipRaceTimes[8];
extern s8 FirstChampionshipRace;
extern s16 ChampionshipWon;
extern s16 PasswordWeather;
extern s16 PasswordCourse;
extern s16 PasswordDifficultyBits;
extern s16 PasswordGameKindBits;
void PasswordEntryEnd(void);
// Not wrRace.h's s32: ExitPasswordMenu stores the result with no extsh, so this file's own prototype was probably
// s16, while the definition in wrRace.c only matches as s32. Don't include wrRace.h here, it would conflict.
s16 GetWeatherIndexForDifficulty(s16 difficulty, s32 weather);
extern s16 CourseFrameSlideIdx;
extern s16 CourseFrameSlideStep;
extern s16 lbl_806917C0;
extern s16 lbl_806917C2;
extern f32 lbl_806917C4;
extern s16 MenuShakeWaterPending;
// A handshake: the character select sets MenuJetSkiPickPending, the menu jet ski's next draw sets
// MenuJetSkiDrawnAfterPick, and the menu waits for it before leaving.
extern u16 MenuJetSkiDrawnAfterPick;
extern u16 MenuJetSkiPickPending[4];
extern s16 MenuFadeInLastPulseIdx;
extern s16 MenuFadeInDoneMaybe;
extern GXColor MenuTransitionOpacityR;
extern s16 MenuArrowBlinkFadingOut;
extern s16 MenuArrowBlinkAlpha;
extern f32 MenuArrowTransparencyVal;
extern s16 MenuFadeInOutVar;

extern s32 CurrentMenu;
extern Sprite* CurrentMenuSpritePtr;
extern Sprite* NextMenuSpritePtr;
extern s16 MenuTransitionState;
extern s16 RecordsTabSelectionMaybe;
extern s16 MultiplayerCustomizeCursorRow[4];
extern s16 MultiplayerCharSelectUseSnapshot;
extern f32 SinTable[4096];
extern s16 SwatchRipplePhase;
extern s16 WentForwardBackwardInMenus;
extern f32 SavedGameStateTimer;
extern s8 CustomColorIdxPerCharArray[8];
extern s8 LooseTightPerCharArray[8];
extern s8 AccelSpeedPerCharArray[8];
extern s8 LastSubmenuSelectionPerGameKind[8];
extern s16 PasswordOptionUnlocked;
extern s16 RecordsDifficulty;
extern f32 RumbleMenuFloat;
extern s32 RumbleEnabledOnEntry;
extern s16 RumbleSaveConfirmed;
extern s32 RumbleDemoPulseTimer;
extern s32 DolphinParkCleared;
extern s16 ChampionshipCleared[4];
extern s32 GameStateAfterTransition;
extern s16 SaveConfirmPopupAnswer[4];
extern s32 MenuMovieState;
extern s16 MenuMovieFadeTimer;
extern s16 RestoreJsrgeousPalettesOnMemCardExitMaybe;
extern s32 BackMenu;
extern Sprite* MaskSprite;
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

// fabricated name: no code in the binary reads it (PickChampionshipWeatherForecast's dead read is a guess); its only
// long name, "Cloudy-Rainy", comes first in .data.
static char* WeatherDebugNames[5] = { "Sunny", "Cloudy", "Cloudy-Rainy", "Rainy", "Stormy" };

// The forecast for the modes where the player picks the weather: race i has weather i, up to 4.
u8 DefaultForecast[8] = { 0, 1, 2, 3, 4, 4, 4, 4 }; // .sdata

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
s32 NextMenu = -1; // .sdata
static s16 ChampionshipSubmenuDescriptors[4] = { 18, 26, 22, 19 }; // .sdata
static s16 StuntSubmenuDescriptors[3] = { 28, 24, 21 }; // .sdata
static s16 TimeAttackSubmenuDescriptors[3] = { 28, 24, 21 }; // .sdata
static s16 MultiplayerSubmenuDescriptors[4] = { 27, 23, 20, 32 }; // .sdata

// .bss, 0x8062D028-0x80631EA0: statics first, then the globals in order of first use.
static s8 CourseInMode[12];
static s8 CourseInDifficulty[12];
static s16 MenuFadeInPulsePeaked[12];
static f32 MenuFadeInPulseValues[27];
static GXTexObj FrameBufCopyTexObj;
static GXTexObj MaskTexObj;
static s8 MultiplayerCustomColorIdx[4][8]; // [pad][character]
static s8 MultiplayerLooseTight[4][8]; // [pad][character]
static s8 MultiplayerAccelSpeed[4][8]; // [pad][character]
CourseSelectDifficultyState CourseSelectStates[3];
MenuItemAnim GameModeItemAnims[7];
MenuItemAnim CharSelectIconAnims[8];
MenuItemAnim CharSelectCursorCharAnim;
MenuItemAnim CustomColorSwatchAnims[4];
s8 MultiplayerCustomColorTaken[8][4]; // [character][custom color]
s16 MultiplayerCharSelectStatBarsShown[8][5]; // [character][stat bar]
JetSki JetSkisMenuSnapshot[4];
MenuItemAnim CourseIconAnims[10];
MenuItemAnim WeatherIconAnims[10]; // TODO: layout unknown
MenuItemAnim CourseTitleAnim;
char CourseVariantUnlocked[10][21];
s16 ChampionshipCourseRank[10]; // by course: the 0-based place, -1 not raced, -2 retired, -3 retire status 4
s16 ChampionshipRaceCourse[10];
s32 DirectionRepeatTimers[4][4]; // [pad][direction]
f32 AudioSettingsSpeakerPulse[4];
GXTexObj RumbleRippleTexObj;
u8 lbl_80631E80[0x1E];

// TODO: fabricated. It puts the globals in their order of first use until every function that uses one is written;
// remove it then, if the layout still matches without it.
static void BssOrderPlaceholder(void) {
    CourseSelectStates[0].courseSelection = 0;
    GameModeItemAnims[0].state = 0;
    CharSelectIconAnims[0].state = 0;
    CharSelectCursorCharAnim.state = 0;
    CustomColorSwatchAnims[0].state = 0;
    MultiplayerCustomColorTaken[0][0] = 0;
    MultiplayerCharSelectStatBarsShown[0][0] = 0;
    *(s32*)&JetSkisMenuSnapshot[0].gravityY = 0; // integer stores: a float 0 would put 0.0f first in .sdata2
    CourseIconAnims[0].state = 0;
    WeatherIconAnims[0].state = 0;
    CourseTitleAnim.state = 0;
    CourseVariantUnlocked[0][0] = 0;
    ChampionshipCourseRank[0] = 0;
    ChampionshipRaceCourse[0] = 0;
    DirectionRepeatTimers[0][0] = 0;
    *(s32*)AudioSettingsSpeakerPulse = 0;
    RumbleRippleTexObj.dummy[0] = 0;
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
                items[i].value = CharSelectIconOutScales[i][frame];
            } else {
                items[i].value = CourseIconOutScales[i][frame];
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
        if (CharCourseSlideTransition != 0) {
            MenuTransitionState = 8;
        } else {
            MenuTransitionState = 0;
        }
    } else if (WentForwardBackwardInMenus == 2) {
        if (CharCourseSlideTransition != 0) {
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

// The DEBUG_PRINTs before each return make the [course][weather] row an IR common
// subexpression, so it is a register value and the path loads with lwzx, as in the original (otherwise add and
// lwz 0x0). No plain spelling found does it: row locals of every type are copy-propagated away, and other table
// shapes, casts, helpers and index types change nothing (see the ledger and docs/matching/addressing.md).
// The `state` pointer is the spelling of GetCourseSfxEnvIdsMaybe_8009b9e0.
char* GetCourseMovieFilePath(void) {
    CourseSelectDifficultyState* state;
    s16 course;
    s16 weather;
    s16 difficulty;

    state = &CourseSelectStates[GameKind.difficulty];
    course = CourseMenuOrder[state->courseSelection];
    if (IsExhibition) {
        return "Movies/dolphin.mvm";
    }
    if (course == 3 && CourseVariantPerRace[course][WeatherOrRaceIndex] == 19) {
        return "Movies/mfnight.mvm";
    }
    if (GameKind.kind == 4) {
        weather = CourseVariantFiles[course][20].weatherType;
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
        DEBUG_PRINT("movie %s\n", MovieFilePathList[course][weather][difficulty]);
        return MovieFilePathList[course][weather][difficulty];
    }
    if (GameKind.kind == 2 || (GameKind.multiplayerStunt == 1 && GameKind.kind == 3)) {
        weather = CourseVariantFiles[course][StuntCourseVariants[course][GameKind.difficulty]].weatherType;
        DEBUG_PRINT("movie %s\n", MovieFilePathList[course][weather][GameKind.difficulty]);
        return MovieFilePathList[course][weather][GameKind.difficulty];
    }
    DEBUG_PRINT("movie %s\n", MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty]);
    return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];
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
        *weather = CourseVariantFiles[GameKind.course][GameKind.weather].weatherType;
        *waves = CourseVariantFiles[GameKind.course][GameKind.weather].field4_0x3d;
        return;
    }
    course = CourseMenuOrder[state->courseSelection];
    if (GameKind.kind == 2 || (GameKind.kind == 3 && GameKind.multiplayerStunt == 1)) {
        variant = StuntCourseVariants[course][GameKind.difficulty];
        *weather = CourseVariantFiles[course][variant].weatherType;
    } else {
        variant = CourseVariantPerRace[course][race];
        *weather = WeatherForecast[race];
    }
    *waves = CourseVariantFiles[course][variant].field4_0x3d;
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
    GXLoadTexObj(&FrameBufCopyTexObj, GX_TEXMAP0);
    GXLoadTexObj(&MaskTexObj, GX_TEXMAP1);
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

// TODO: registers only (2 lines): the original has inDifficulty in r12, ours in r6. It only gets r12 if it
// interferes with the address `&CourseInMode[course]` or the clamp's courseSelection temp (both r6), which it
// doesn't here. No declaration order or creation order gives it (mwcc_explain), mwcc_whatif finds no decision,
// rewrite_search nothing. The local declared after tries, or in the loop body, changes the code (92 wrong lines);
// an s32/u8 local (91), an inMode local too (14), a local for champCourseRaced[course] (same or worse), s32 course or
// swapped declarations (no change); no local, the test of inDifficulty first (57, 71), nested ifs or a for loop
// (no change). An edge between inDifficulty and the address of its own load (mwcc_explain --replay "link") gives
// every register, so the address outlives the load in the original, or inDifficulty is live before it is set.
// Also no change: the condition as nested ifs, `*(CourseInMode + course)`; worse: the CourseInMode test or the
// GameKind.kind test first (18 masked).
// The extra neighbour can be an instruction that the peephole deletes after colouring: the permuter matched with
// `course = (ll = CourseMenuOrder[...]);` and a `long long ll` (fakematch: the dead high word's srawi takes r6),
// and `CourseInDifficulty[course] = inDifficulty;` vanishes too but renumbers the IR temps (29). No plausible
// source found: casts to s16/s32 in the compares, an inMode local of each type, other types for course/start,
// dead stores of each type (removed by the IR) change nothing.
// The srawi survives because it writes the carry (register-allocation.md), but in this loop the IR removes every
// dead store and empty `if` that could leave one: `x = course / 2`, `>> 1`, `% 2` into s16/s32/int/long long
// locals, `long long x = course;`, and 20 empty checks on course, inDifficulty, start and tries, at two places,
// all give the same code.
// A DEBUG_PRINT argument does survive the loop's IR: `DEBUG_PRINT("course %d", 8 - course);` (subfic) or
// `course >> 1` (srawi) after the course load gives inDifficulty r12 but swaps course and inDifficulty (r11/r12),
// and with an empty `if (course < 0 || course >= 10) {}` before it matches (0). Not kept: nothing calls for the
// arithmetic; `course`, `course / 2`, `course != 0` and `course + 1` printed change nothing.
// The prints of the other two functions of this kind don't fit here: `course / 10`, `% 10`, `/ 5`, `/ 3` and those
// of courseSelection or tries give 27 to 50 (the magic division stays), at the course load, after inDifficulty or
// before `tries++`, with or without the range check; `course - 1` and `tries >> 1` change nothing.
// Matches (0, 2026-12-07): `DEBUG_PRINT("%d", (int)inDifficulty);` in the clamp blocks or just before the course
// lookup (print_probe.py --early), which reads the previous candidate's value (an unset one on the first try)
// and keeps inDifficulty live across the back edge, as the replay above asked; at the end of the body it does
// nothing. Not kept yet: a print of the previous try needs a reason. No change: nested empty checks on course.
// Not a dead carry (2026-12-07): any read of inDifficulty that survives the IR (a cast, `+ 0`) works, a bare
// name doesn't. Best candidate: a trace of the candidate placed one line early, between the course and the
// inDifficulty loads, `DEBUG_PRINT("course %d difficulty %d\n", course, (int)inDifficulty);` (0): it would
// print the previous try's inDifficulty. The `(int)` stands for the promotion of a real variadic call. Rejected
// by the user (2026-12-07), kept here in case a more plausible debug print turns up. At the top, at the end or before the OSReport: 2.
s32 CourseSelectCycleCourse(s16 dir) {
    CourseSelectDifficultyState* state;
    s8 inDifficulty;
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
        inDifficulty = CourseInDifficulty[course];
        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == 1 &&
            inDifficulty == 1) {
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
    if (GameKind.kind == 1 || GameKind.kind == 2 || (GameKind.kind == 3 && GameKind.multiplayerStunt == 0)) {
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
    } else if (GameKind.kind == 4 || (GameKind.kind == 3 && GameKind.multiplayerStunt == 1)) {
        NumCoursesForMode = 8;
        CourseInDifficulty[8] = ChampionshipCleared[0];
        CourseInDifficulty[6] = ChampionshipCleared[1];
        CourseInDifficulty[3] = ChampionshipCleared[2];
    } else {
        switch (GameKind.difficulty) {
        case 0:
            CourseInMode[6] = 0;
            CourseInMode[3] = 0;
            if (GameKind.kind == 1 || GameKind.kind == 2 || (GameKind.kind == 3 && GameKind.multiplayerStunt == 0)) {
                NumCoursesForMode = 5;
            } else {
                NumCoursesForMode = 6;
            }
            CourseInDifficulty[8] = ChampionshipCleared[0];
            CourseInDifficulty[6] = ChampionshipCleared[1];
            CourseInDifficulty[3] = ChampionshipCleared[2];
            break;
        case 1:
            CourseInMode[3] = 0;
            if (GameKind.kind == 1 || GameKind.kind == 2 || GameKind.kind == 3) {
                NumCoursesForMode = 6;
            } else {
                NumCoursesForMode = 7;
            }
            CourseInDifficulty[6] = ChampionshipCleared[1];
            CourseInDifficulty[3] = ChampionshipCleared[2];
            break;
        case 2:
            if (GameKind.kind == 1 || GameKind.kind == 2 || GameKind.kind == 3) {
                NumCoursesForMode = 7;
            } else {
                NumCoursesForMode = 8;
            }
            CourseInDifficulty[3] = ChampionshipCleared[2];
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
        MultiplayerPickedCharacter[i] = i;
        for (j = 0; j < 8; j++) {
            MultiplayerCustomColorIdx[i][j] = 0;
            MultiplayerLooseTight[i][j] = 5;
            MultiplayerAccelSpeed[i][j] = 5;
        }
    }
    MenuEnteredFromPause = 0;
    MainMenuEmblemAlpha = 120;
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
    MenuItemsHighlightInit(GameModeItemAnims, 7, GameKind.kind);
}

void ExitMainMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

// Sets up the submenu of the selected game mode: its items, which of them are enabled, and the selection.
// SubmenuItemCount is the number of items.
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
        SubmenuItemCount = 4;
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
        SubmenuItemCount = 3;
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
        SubmenuItemCount = 3;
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
        SubmenuItemCount = 4;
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
        SubmenuItemCount = 2;
        MainMenuSubmenuItemEnabled[0] = 1;
        MainMenuSubmenuItemEnabled[1] = 1;
        SubmenuSelection = 0;
        break;
    case 6:
        if (PasswordOptionUnlocked == 1) {
            SubmenuItemCount = 6;
            MainMenuSubmenuItemEnabled[0] = 1;
            MainMenuSubmenuItemEnabled[1] = 1;
            MainMenuSubmenuItemEnabled[2] = 1;
            MainMenuSubmenuItemEnabled[3] = 1;
            MainMenuSubmenuItemEnabled[4] = 1;
            MainMenuSubmenuItemEnabled[5] = 1;
        } else {
            SubmenuItemCount = 5;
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
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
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
            GameStateAfterTransition = 0;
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
                MenuExitDelay = 1;
                MenuTransitionState = 2;
                LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            } else if (GameKind.kind == 6) {
                PlaySfx(0x18, 0x7F, 0x40);
                MainMenuSubmenuOpen = 1;
            } else if (GameKind.kind == 4) {
                PlaySfx(0xD6, 0x7F, 0x40);
                MenuExitDelay = 1;
                MenuTransitionState = 2;
                LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            } else {
                PlaySfx(0x18, 0x7F, 0x40);
                MainMenuSubmenuOpen = 1;
            }
            MenuItemsHighlightInit(GameModeItemAnims, 7, GameKind.kind);
            return;
        }
        if (MainMenuSubmenuSlideX == 0 && MainMenuSubmenuOpen == 0 &&
            (ButtonDownBitfield[0] & (PAD_BUTTON_DOWN | PAD_BUTTON_UP))) {
            SavedGameStateTimer = GameStateTimer;
            MenuShakeWaterPending = 1;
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
        MenuItemsHighlightUpdate(GameModeItemAnims, 7, GameKind.kind, 0x1A);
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
        WeatherForecast = DefaultForecast;
        PickWeatherVariantPerCourse();
        break;
    case 3:
        LoadMenuTPL(&NextMenuSpritePtr, "MENUMCHR.TPL");
        GameKind.multiplayerStunt = 0;
        GameKind.numPlayers = NumPads;
        if (DolphinParkCleared == 0) {
            GameKind.difficulty = 0;
            if (SubmenuSelection == 3) {
                GameKind.difficulty = 0;
                GameKind.multiplayerStunt = 1;
            } else {
                GameKind.difficulty = SubmenuSelection;
            }
        } else if (SubmenuSelection == 3) {
            GameKind.difficulty = 0;
            GameKind.multiplayerStunt = 1;
        } else {
            GameKind.difficulty = SubmenuSelection;
        }
        WeatherForecast = DefaultForecast;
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
    SubmenuSelection = SubmenuSelection < 0 ? SubmenuItemCount - 1 : SubmenuSelection;
    SubmenuSelection = SubmenuSelection >= SubmenuItemCount ? 0 : SubmenuSelection;
    while (!MainMenuSubmenuItemEnabled[SubmenuSelection]) {
        SubmenuSelection += dir;
        SubmenuSelection = SubmenuSelection < 0 ? SubmenuItemCount - 1 : SubmenuSelection;
        SubmenuSelection = SubmenuSelection >= SubmenuItemCount ? 0 : SubmenuSelection;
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
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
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
                    GameStateAfterTransition = 11;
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
                    GameStateAfterTransition = 11;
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
            MenuExitDelay = 1;
            MenuTransitionState = 2;
            MainMenuApplySubmenuSelection();
            return;
        }
        if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && MainMenuSubmenuSlideX == 293) {
            PlaySfx(0x17, 0x7F, 0x40);
            MainMenuSubmenuOpen = 0;
            MenuItemsHighlightInit(GameModeItemAnims, 7, GameKind.kind);
            SavedGameStateTimer = GameStateTimer;
            return;
        }
        if (PasswordOptionUnlocked == 0 && (ButtonPressedBitfield[0] & PAD_BUTTON_START) &&
            (ButtonPressedBitfield[0] & PAD_BUTTON_X) && (ButtonPressedBitfield[0] & PAD_TRIGGER_Z) &&
            GameKind.kind == 6 && MainMenuSubmenuSlideX == 293) {
            PlaySfx(0xCC, 0x7F, 0x40);
            SubmenuItemCount = 6;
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
        MenuItemsHighlightUpdate(GameModeItemAnims, 7, GameKind.kind, 0x1A);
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
        if (GameModeItemAnims[i].state != 0) {
            CurrentMenuSpritePtr->descriptor = MainMenuModeIconDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 303, MainMenuModeIconY[i], GameModeItemAnims[i].progress,
                                    0.9f * GameModeItemAnims[i].value);
            CurrentMenuSpritePtr->descriptor = MainMenuModeNameDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 353, MainMenuModeNameY[i], GameModeItemAnims[i].progress,
                                    GameModeItemAnims[i].value);
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    for (i = 0; i < 7; i++) {
        if (GameModeItemAnims[i].state == 0) {
            CurrentMenuSpritePtr->descriptor = MainMenuModeIconDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 303 - MainMenuSubmenuSlideX, MainMenuModeIconY[i],
                                    GameModeItemAnims[i].progress, GameModeItemAnims[i].value);
            CurrentMenuSpritePtr->descriptor = MainMenuModeNameDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 375 - MainMenuSubmenuSlideX, MainMenuModeNameY[i],
                                    GameModeItemAnims[i].progress, GameModeItemAnims[i].value);
            if (GameModeItemAnims[i].shakeWaterPending != 0) {
                if (i < 5) {
                    ShakeWaveBGWater(336, MainMenuModeIconY[i] + 33, 33, 100);
                } else {
                    ShakeWaveBGWater(336, MainMenuModeIconY[i] + 33, 22, 100);
                }
                GameModeItemAnims[i].shakeWaterPending = 0;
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

// fabricated: the blinking color of a selected row, like wrPause's PausePulseColor
static inline u32 MenuPulseColor(void) {
    u32 color = ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;

    return color;
}

// The items of the open submenu, below the game mode's icon: gray when locked, pulsing when selected.
// The time attack submenu shows the ghost icon next to the difficulty of the loaded ghost.
void MainMenuSubmenuDraw(void) {
    s32 i;
    s32 y;
    s32 r, g, b;

    switch (GameKind.kind) {
    case 0:
        y = MainMenuModeIconY[0] + 60;
        for (i = 0; i < 4; i++, y += 30) {
            if (MainMenuSubmenuItemEnabled[i] == 0) {
                CurrentMenuSpritePtr->color1 = 0x808080FF;
            } else if (SubmenuSelection == i) {
                r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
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
                r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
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
                r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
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
                r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            CurrentMenuSpritePtr->descriptor = MultiplayerSubmenuDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, 82, y);
        }
        break;
    case 6:
        y = MainMenuModeIconY[6] - (SubmenuItemCount - 1) * 30 - 15;
        if (PasswordOptionUnlocked == 1) {
            for (i = 0; i < 6; i++, y += 30) {
                if (MainMenuSubmenuItemEnabled[i] == 0) {
                    CurrentMenuSpritePtr->color1 = 0x808080FF;
                } else if (SubmenuSelection == i) {
                    r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                    g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                    b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                    CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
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
                    r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                    g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                    b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                    CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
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
        MainMenuEmblemAlpha -= 10;
        MainMenuEmblemAlpha = MainMenuEmblemAlpha < 0 ? 0 : MainMenuEmblemAlpha;
    } else if (MainMenuSubmenuSlideX == 0) {
        MainMenuEmblemAlpha += 10;
        MainMenuEmblemAlpha = MainMenuEmblemAlpha > 120 ? 120 : MainMenuEmblemAlpha;
    }
    CurrentMenuSpritePtr->alpha = MainMenuEmblemAlpha;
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

s16 MenuMovieDimAlpha = 255; // .sdata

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
    MenuShakeWaterPending = 0;
    StopTHPVideoAndFree();
    MenuMovieState = 0;
    MenuTransitionOpacityR.a = 0;
    MenuJetSkiDrawnAfterPick = 0;
    MenuJetSkiPickPending[0] = 0;
    MenuMovieDimAlpha = 0xFF;
    CharSelectCursor = JetSkis[0].character;
    JetSkis[0].customColorIdx = CustomColorIdxPerCharArray[JetSkis[0].character];
    JetSkis[0].accelSpeed = AccelSpeedPerCharArray[JetSkis[0].character];
    JetSkis[0].looseTight = LooseTightPerCharArray[JetSkis[0].character];
    LoadMenuJetSkiIfNeeded();
    MenuJetSkiAlpha = MenuFadeInOutVar;
    CharSelectMusicDelay = 15;
    if (GetPlayingMusicFileIdx() < 0x10) {
        FadeOutMusic(15);
    }
    ResetTopSpeedPoints();
    MenuItemsHighlightInit(CharSelectIconAnims, 8, JetSkis[0].character);
    if (CharCourseSlideTransition == 0) {
        MenuItemsHighlightInit(&CharSelectCursorCharAnim, 1, JetSkis[0].character);
        CharSelectCursorCharAnim.unk16 = JetSkis[0].character;
        CharSelectCursorCharAnim.progress = 0.0f;
        CharSelectCursorCharAnim.value = 1.0f;
        CharSelectCursorCharAnim.state = 0;
    } else {
        MenuItemsHighlightInit(&CharSelectCursorCharAnim, 1, JetSkis[0].character);
        CharSelectCursorCharAnim.state = 3;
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

// fabricated: the original converts the u16 voice to u16 again before PlaySfx, so it passed through a wider
// value; a parameter coalesces where an `s32 voice` local leaves an `mr`.
static inline void PlayCharacterVoice(s32 voice) {
    PlaySfx(voice, -VoiceVolSetting, 64);
}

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
            MenuItemsTransitionInUpdateMaybe(CharSelectIconAnims, 8, CharSelectCursor);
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
            MenuItemsTransitionOutUpdateMaybe(CharSelectIconAnims, 8, CharSelectCursor);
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
        MenuItemsTransitionInUpdateMaybe(CharSelectIconAnims, 8, CharSelectCursor);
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
        MenuItemsTransitionOutUpdateMaybe(CharSelectIconAnims, 8, CharSelectCursor);
        if (InCharacterCustomizeScreen == 0) {
            MenuJetSkiAlpha = MenuFadeInOutVar;
        }
    } else if (MenuTransitionState == 2) {
        MenuExitDelay = MenuExitDelay > 0 ? MenuExitDelay - 1 : 0;
        MenuMovieFadeUpdate();
        if ((MenuExitDelay == 0 && (MenuMovieState == 9 || MenuMovieState == 0) && MenuJetSkiDrawnAfterPick != 0) ||
            InCharacterCustomizeScreen != 0) {
            if (GameKind.kind == 3 || GameKind.kind == 5 || MenuEnteredFromPause != 0) {
                WentForwardBackwardInMenus = 1;
                MenuTransitionState = 4;
                CharCourseSlideTransition = 0;
            } else {
                WentForwardBackwardInMenus = 1;
                MenuTransitionState = 9;
                CharToCourseTransitionVal = 0.0f;
                CourseFrameSlideIdx = 0;
                CourseFrameSlideStep = 1;
                CharCourseSlideTransition = InCharacterCustomizeScreen == 1 ? 0 : 1;
            }
        }
    } else if (MenuTransitionState == 5 || MenuTransitionState == 10) {
        if (InCharacterCustomizeScreen == 0 && GameKind.kind == 5) {
            JetSkis[0].committedCharacter = JetSkis[0].character;
            AssignCpuCharacters(1);
            NextMenu = -1;
            ScreenTransitionFlags = 0xC0000000;
            GameStateAfterTransition = GameKind.kind == 5 ? 14 : 5;
            FadeOutMusic(15);
            MenuTransitionState = 7;
        } else if (InCharacterCustomizeScreen == 0 && MenuEnteredFromPause != 0) {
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
        MenuJetSkiAlpha = 255.0f * (1.0f - CharSelectCursorCharAnim.progress);
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && CharSelectCursorCharAnim.state == 0 && CharSelectCursor == JetSkis[0].character) {
            music = JetSkis[0].character + 16;
            if (music != GetPlayingMusicFileIdx()) {
                FadeOutMusic(10);
            }
            PlayMusicStream(music, -1, 0, 1);
            character = JetSkis[0].character;
            if (character >= 8) {
                character = 0;
            }
            voice = CharacterVoiceSfx[character].unk14;
            if (SoundTestCheatEnabled != 0 && JetSkis[0].character == SoundTestCheatCharacter) {
                voice = 221;
            }
            PlayCharacterVoice(voice);
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            MenuTransitionState = 2;
            InCharacterCustomizeScreen = 0;
            MenuShakeWaterPending = 1;
            MenuFadeInOutVar = 255;
            MenuJetSkiPickPending[0] = 1;
            if (PasswordAcceptedOrDolphinMode != 0 && GameKind.kind != 0 && GameKind.kind != 4) {
            PlaySfx(204, 127, 64);
            FadeOutMusic(15);
            JetSkis[0].committedCharacter = JetSkis[0].character;
            AssignCpuCharacters(1);
            ScreenTransitionFlags = 0xC0000000;
            GameStateAfterTransition = 9;
            MenuTransitionState = 7;
            NextMenu = -1;
            MenuFadeAlpha = 255;
            SpriteScale = 1.0f;
            return;
            }
            if (GameKind.kind != 5) {
                if (MenuEnteredFromPause != 0) {
                PlaySfx(204, 127, 64);
                FadeOutMusic(10);
                JetSkis[0].committedCharacter = JetSkis[0].character;
                AssignCpuCharacters(1);
                ScreenTransitionFlags = 0xC0000000;
                GameStateAfterTransition = 9;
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
        if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && CharSelectCursorCharAnim.state == 0 && CharSelectCursor == JetSkis[0].character) {
            PlaySfx(23, 127, 64);
            if (GetPlayingMusicFileIdx() >= 16) {
                FadeOutMusic(10);
            }
            InCharacterCustomizeScreen = 0;
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 2;
            CharCourseSlideTransition = 0;
            MenuFadeInOutVar = 255;
            LoadMenuTPL(&NextMenuSpritePtr, "MENUMODE.TPL");
            return;
        }
        if ((ButtonDownBitfield[0] & PAD_TRIGGER_Z) && CharSelectCursorCharAnim.state == 0 && CharSelectCursor == JetSkis[0].character) {
            music = JetSkis[0].character + 16;
            if (music != GetPlayingMusicFileIdx()) {
                FadeOutMusic(10);
            }
            PlayMusicStream(music, -1, 0, 1);
            PlaySfx(24, 127, 64);
            MenuExitDelay = 1;
            MenuTransitionState = 2;
            MenuShakeWaterPending = 1;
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
                MenuShakeWaterPending = 1;
                if (CharSelectCursor == JetSkis[0].character) {
                    CharSelectCursor = JetSkis[0].character + 1;
                    CharSelectCursor = CharSelectCursor > 7 ? 0 : CharSelectCursor;
                } else {
                    CharSelectIconAnims[CharSelectCursor].state = 4;
                    CharSelectIconAnims[CharSelectCursor].speed = 0.4f;
                    CharSelectCursor++;
                    CharSelectCursor = CharSelectCursor > 7 ? 0 : CharSelectCursor;
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                MenuShakeWaterPending = 1;
                if (CharSelectCursor == JetSkis[0].character) {
                    CharSelectCursor = JetSkis[0].character - 1;
                    CharSelectCursor = CharSelectCursor < 0 ? 7 : CharSelectCursor;
                } else {
                    CharSelectIconAnims[CharSelectCursor].state = 4;
                    CharSelectIconAnims[CharSelectCursor].speed = 0.4f;
                    CharSelectCursor--;
                    CharSelectCursor = CharSelectCursor < 0 ? 7 : CharSelectCursor;
                }
            }
        } else if (CharSelectMusicDelay > 0 && JetSkis[0].character == CharSelectCursor && CharSelectCursorCharAnim.state == 0) {
            CharSelectMusicDelay--;
            if (CharSelectMusicDelay == 0) {
                music = JetSkis[0].character + 16;
                if (music != GetPlayingMusicFileIdx()) {
                    FadeOutMusic(10);
                }
                PlayMusicStream(music, -1, 0, 1);
            }
        }
        if (CharSelectCursor != JetSkis[0].character && CharSelectCursorCharAnim.state == 0) {
            FadeOutMusic(15);
            CharSelectMusicDelay = 15;
            CharSelectCursorCharAnim.state = 4;
            CharSelectCursorCharAnim.progress = 0.0f;
            CharSelectCursorCharAnim.speed = 0.2f;
        }
        if (MenuJetSkiAlpha == 0) {
            JetSkis[0].character = CharSelectCursor;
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
        MenuItemsHighlightUpdate(CharSelectIconAnims, 8, CharSelectCursor, 26);
        MenuMovieFadeUpdate();
    }
}

void DrawCharacterSelectIconRow(void) {
    s32 i;
    s32 x;

    x = 70;
    CurrentMenuSpritePtr->alpha = 120;
    for (i = 0; i < 8; i++) {
        if (CharSelectIconAnims[i].state != 0) {
            CurrentMenuSpritePtr->descriptor = 16;
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, CharSelectIconAnims[i].progress, CharSelectIconAnims[i].value);
            CurrentMenuSpritePtr->descriptor = CharSelectIconDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, CharSelectIconAnims[i].progress, CharSelectIconAnims[i].value);
        }
        x += 60;
    }
    x = 70;
    CurrentMenuSpritePtr->alpha = 255;
    for (i = 0; i < 8; i++) {
        if (CharSelectIconAnims[i].state == 0) {
            CurrentMenuSpritePtr->descriptor = 16;
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, CharSelectIconAnims[i].progress, CharSelectIconAnims[i].value);
            CurrentMenuSpritePtr->descriptor = CharSelectIconDescriptors[i];
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, CharSelectIconAnims[i].progress, CharSelectIconAnims[i].value);
            if (CharSelectIconAnims[i].shakeWaterPending) {
                ShakeWaveBGWater(x + 35, 404, 45, 100);
                CharSelectIconAnims[i].shakeWaterPending = 0;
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
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, CharSelectIconAnims[i].progress, CharSelectIconAnims[i].value);
        CurrentMenuSpritePtr->descriptor = CharSelectIconDescriptors[i];
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x, 369, CharSelectIconAnims[i].progress, CharSelectIconAnims[i].value);
        if (CharSelectIconAnims[i].shakeWaterPending) {
            ShakeWaveBGWater(x + 35, 404, 45, 100);
            CharSelectIconAnims[i].shakeWaterPending = 0;
        }
        x += 60;
    }
    CurrentMenuSpritePtr->alpha = 255;
}

// The name of the character under the cursor, animated like CourseSelectDrawCourseTitle.
void DrawCharacterSelectCursorCharSprite(void) {
    f32 t;

    switch (CharSelectCursorCharAnim.state) {
    case 0:
        if (CharSelectCursorCharAnim.unk16 != CharSelectCursor) {
            CharSelectCursorCharAnim.state = 1;
            CharSelectCursorCharAnim.speed = 0.2f;
        }
        break;
    case 1:
        CharSelectCursorCharAnim.progress += CharSelectCursorCharAnim.speed;
        CharSelectCursorCharAnim.progress = CharSelectCursorCharAnim.progress > 1.0f ? 1.0f : CharSelectCursorCharAnim.progress;
        if (1.0f == CharSelectCursorCharAnim.progress) {
            CharSelectCursorCharAnim.state = 3;
            CharSelectCursorCharAnim.unk16 = CharSelectCursor;
        }
        CharSelectCursorCharAnim.value = (1.0f - CharSelectCursorCharAnim.progress) + 0.8f * CharSelectCursorCharAnim.progress;
        break;
    case 4:
        CharSelectCursorCharAnim.progress += CharSelectCursorCharAnim.speed;
        CharSelectCursorCharAnim.progress = CharSelectCursorCharAnim.progress > 1.0f ? 1.0f : CharSelectCursorCharAnim.progress;
        CharSelectCursorCharAnim.unk18 = 0;
        if (1.0f == CharSelectCursorCharAnim.progress) {
            CharSelectCursorCharAnim.state = 3;
            CharSelectCursorCharAnim.unk16 = CharSelectCursor;
        }
        CharSelectCursorCharAnim.value = (1.0f - CharSelectCursorCharAnim.progress) + 0.8f * CharSelectCursorCharAnim.progress;
        break;
    case 2:
        CharSelectCursorCharAnim.value = 0.75f;
        CharSelectCursorCharAnim.state = 3;
        CharSelectCursorCharAnim.unk18 = 0;
        break;
    case 3:
        CharSelectCursorCharAnim.progress -= CharSelectCursorCharAnim.speed;
        CharSelectCursorCharAnim.progress = CharSelectCursorCharAnim.progress < 0.0f ? 0.0f : CharSelectCursorCharAnim.progress;
        if (0.0f == CharSelectCursorCharAnim.progress) {
            WaveBG_AddRippleRect(109, 290, 260, 60, 100);
            CharSelectCursorCharAnim.state = 0;
            CharSelectCursorCharAnim.value = 1.0f;
        } else if (CharSelectCursorCharAnim.progress >= 0.25f) {
            t = 1.818f * (CharSelectCursorCharAnim.progress - 0.2f);
            CharSelectCursorCharAnim.value = 1.1f * (1.0f - t) + 0.85f * t;
        } else {
            t = 1.818f * (CharSelectCursorCharAnim.progress - 0.2f);
            CharSelectCursorCharAnim.value = (1.0f - t) + 1.1f * t;
        }
        break;
    }
    CurrentMenuSpritePtr->descriptor = CharSelectNameDescriptors[CharSelectCursorCharAnim.unk16];
    if (CharSelectCursorCharAnim.state != 0) {
        CharSelectCursorCharAnim.value = CharSelectCursorCharAnim.value < 0.1f ? 0.1f : CharSelectCursorCharAnim.value;
        CurrentMenuSpritePtr->alpha = 255.0f * CharSelectCursorCharAnim.value;
        CurrentMenuSpritePtr->alpha = CurrentMenuSpritePtr->alpha > 255 ? 255 : CurrentMenuSpritePtr->alpha;
    }
    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 109, 290, CharSelectCursorCharAnim.progress, CharSelectCursorCharAnim.value);
    CurrentMenuSpritePtr->alpha = 255;
}

// Draws the menu movie and copies it to FrameBufCopy, while the menu is faded in enough.
// fabricated: the movie block that the course and character select screens share.
// TODO: rect is a guess for the 8 dead frame bytes that every caller has below white (any struct local declared
// before white and folded away fits).
static void CopyMovieFrame(void) {
    struct {
        s16 x, y, w, h;
    } rect;
    GXColor white = { 255, 255, 255, 255 };

    rect.x = 0;
    rect.y = 5;
    rect.w = 389;
    rect.h = 279;
    if (MenuFadeInOutVar > 128) {
        Setup2DRenderState();
        DrawTHPMovie(white);
        GXSetTexCopySrc(rect.x, rect.y, rect.w, rect.h);
        GXSetTexCopyDst(rect.w, rect.h, GX_TF_RGB565, GX_FALSE);
        GXCopyTex(FrameBufCopy, GX_FALSE);
        GXPixModeSync();
    }
}

// fabricated: the blinking arrow of the character select, with a named color like DrawStuntModeCourseSelectWeather's.
// Its slot is the original's dead object under CopyMovieFrame's locals in DrawCharacterSelect's frame.
static void DrawCharacterSelectArrow(void) {
    u32 color = 0xFFC800FF;

    CurrentMenuSpritePtr->descriptor = 13;
    CurrentMenuSpritePtr->color1 = color;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);
    CurrentMenuSpritePtr->alpha = 255;
}

// The character select: the rider's movie in the frame, the name, the icon row and the stat bars, which grow or shrink
// one point per frame towards the selected character's values.
// TODO: 1 register left: the arrow's descriptor 13 is in r5 in the original, r0 in ours, the only arrow of the 14
// in this unit written with r5, so this arrow's source differs from the others'; mwcc_explain finds no renumbering or
// graph edit that gives r5 and mwcc_whatif no decision.
// The arrow helper puts its `color`'s 4 bytes below white, like the original's frame (6 to 2 lines, 4 to 0 with
// registers masked); a local or parameter for the descriptor or the position (s16, s32, int) changes nothing, and
// local x/y, alpha or color-first store orders are worse.
// The other code that differs from DrawCharacterSelectTransitionToCustomize is the dim of the stats: a
// `static s32 ScaleAlpha(s32 alpha) { return (f32)(alpha * MenuMovieDimAlpha) / 255.0f; }` puts its result temp
// below white too, but the sibling's same line only matches written out (28 masked lines with it).
// PAD_STACK(8) stands for 12 bytes between the color's argument copy and the conversion slots: named locals that
// propagation empties (they sit with the named locals), and a single-use local fits: a named dimmed alpha
// replaces 4 bytes of it with no other change.
// Why: the first scheduling run issues the descriptor's sth and the color's addi in the same cycle, the sth first
// (its memory chain to the color store makes it higher), so the 13 is dead before the color is set; `--replay
// "link"` of the two values gives r5. So in the original the color was computed before the descriptor's store.
void DrawCharacterSelect(void) {
    s32 fadeAlpha;
    s32 i;
    s32 j;
    s32 x;
    s32 y;
    s32 step;
    PAD_STACK(8);

    if (MenuMovieState != 0 && MenuMovieState != 9) {
        u8 alpha = MenuTransitionOpacityR.a;

        CopyMovieFrame();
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
        MenuMovieDimAlpha -= 10;
        MenuMovieDimAlpha = MenuMovieDimAlpha < 128 ? 128 : MenuMovieDimAlpha;
    } else {
        MenuMovieDimAlpha += 10;
        MenuMovieDimAlpha = MenuMovieDimAlpha > 255 ? 255 : MenuMovieDimAlpha;
    }
    MenuFadeAlpha = (f32)(fadeAlpha * MenuMovieDimAlpha) / 255.0f;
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
    DrawCharacterSelectArrow();
}

void DrawCharacterSelectTransitionToCustomize(void) {
    s32 fadeAlpha;
    s32 i;
    s32 j;
    s32 x;
    s32 y;
    s32 step;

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
            MenuMovieDimAlpha -= 10;
            MenuMovieDimAlpha = MenuMovieDimAlpha < 128 ? 128 : MenuMovieDimAlpha;
        } else {
            MenuMovieDimAlpha += 10;
            MenuMovieDimAlpha = MenuMovieDimAlpha > 255 ? 255 : MenuMovieDimAlpha;
        }
        MenuFadeAlpha = (f32)(MenuFadeAlpha * MenuMovieDimAlpha) / 255.0f;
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
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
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
        CharSelectCursorCharAnim.progress = 0.1f * (10.0f - t);
        CharSelectCursorCharAnim.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CharSelectNameDescriptors[CharSelectCursorCharAnim.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 109, 290, CharSelectCursorCharAnim.progress, CharSelectCursorCharAnim.value);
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
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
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
        CharSelectCursorCharAnim.progress = 0.1f * CharToCourseTransitionVal;
        CharSelectCursorCharAnim.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CharSelectNameDescriptors[CharSelectCursorCharAnim.unk16];
        CharSelectCursorCharAnim.value = CharSelectCursorCharAnim.value < 0.1f ? 0.1f : CharSelectCursorCharAnim.value;
        CurrentMenuSpritePtr->alpha = 255.0f * CharSelectCursorCharAnim.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 109, 290, CharSelectCursorCharAnim.progress, CharSelectCursorCharAnim.value);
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
    MenuShakeWaterPending = 0;
    BackMenu = 1;
    JetSkis[0].looseTight = LooseTightPerCharArray[JetSkis[0].character];
    JetSkis[0].accelSpeed = AccelSpeedPerCharArray[JetSkis[0].character];
    MenuJetSkiDrawnAfterPick = 0;
    MenuJetSkiPickPending[0] = 0;
    MenuItemsHighlightInit(CustomColorSwatchAnims, 4, JetSkis[0].customColorIdx);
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
        if (MenuJetSkiDrawnAfterPick != 0 || WentForwardBackwardInMenus == 2) {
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
        MenuExitDelay = MenuExitDelay > 0 ? MenuExitDelay - 1 : 0;
        if (MenuExitDelay == 0 && MenuJetSkiDrawnAfterPick != 0) {
            InCharacterCustomizeScreen = 0;
            if (MenuEnteredFromPause != 0) {
                CharCourseSlideTransition = 0;
                MenuTransitionState = 4;
                WentForwardBackwardInMenus = 1;
            } else {
                WentForwardBackwardInMenus = 1;
                MenuTransitionState = 9;
                CharToCourseTransitionVal = 0.0f;
                CharCourseSlideTransition = 1;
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
            CharCourseSlideTransition = 0;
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
        MenuItemsHighlightUpdate(CustomColorSwatchAnims, 4, JetSkis[0].customColorIdx, 26);
    }
}

// The four custom color swatches of the character customize screen; the selected one makes ripples.
void DrawCustomizeColorSwatches(void) {
    s32 i;

    for (i = 0; i < 4; i++) {
        if (CustomColorSwatchAnims[i].state != 0) {
            CurrentMenuSpritePtr->descriptor = 15;
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, CustomColorSwatchX[i], 148, CustomColorSwatchAnims[i].progress,
                                    CustomColorSwatchAnims[i].value);
            CurrentMenuSpritePtr->descriptor = 16;
            CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[JetSkis[0].character][i];
            DrawSpriteTintedOnWater(CurrentMenuSpritePtr, CustomColorSwatchX[i], 148, CustomColorSwatchAnims[i].progress,
                                    CustomColorSwatchAnims[i].value);
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    for (i = 0; i < 4; i++) {
        if (CustomColorSwatchAnims[i].state == 0) {
            CurrentMenuSpritePtr->descriptor = 15;
            DrawSpriteScaledOnWater(CurrentMenuSpritePtr, CustomColorSwatchX[i], 148, CustomColorSwatchAnims[i].progress,
                                    CustomColorSwatchAnims[i].value);
            CurrentMenuSpritePtr->descriptor = 16;
            CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[JetSkis[0].character][i];
            DrawSpriteTintedOnWater(CurrentMenuSpritePtr, CustomColorSwatchX[i], 148, CustomColorSwatchAnims[i].progress,
                                    CustomColorSwatchAnims[i].value);
            if (CustomColorSwatchAnims[i].shakeWaterPending != 0) {
                WaveBG_AddRippleCircle(CustomColorSwatchX[i] + 31, 179, 32, 100);
                CustomColorSwatchAnims[i].shakeWaterPending = 0;
            } else if (RecordsTabSelectionMaybe == 0) {
                WaveBG_AddRippleCircle(CustomColorSwatchX[i] + 31, 179, 32, 70.0f * SinTable[SwatchRipplePhase & 0xFFF]);
                CustomColorSwatchAnims[i].shakeWaterPending = 0;
                SwatchRipplePhase = (SwatchRipplePhase + 128) & 0xFFF;
            }
        }
    }
    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
}

// The character customize screen: the custom color swatches, then the acceleration and handling bars, with the
// selected row blinking.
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
        CurrentMenuSpritePtr->color1 = MenuPulseColor();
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
        CurrentMenuSpritePtr->color1 = MenuPulseColor();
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
        // TODO: the alpha uses CharSelectCursorCharAnim.value, not value; a leftover from DrawCharacterSelectFadeOut?
        CurrentMenuSpritePtr->alpha = 255.0f * CharSelectCursorCharAnim.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 109, 290, progress, value);
        CurrentMenuSpritePtr->alpha = 255;
    } else {
        CurrentMenuSpritePtr->descriptor = 23;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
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
        CurrentMenuSpritePtr->color1 = MenuPulseColor();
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
        CurrentMenuSpritePtr->color1 = MenuPulseColor();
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
        JetSkis[i].character = MultiplayerPickedCharacter[i];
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
            MultiplayerPickedCharacter[PlayerPadChan[port]] = JetSkis[PlayerPadChan[port]].character;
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
            MultiplayerPickedCharacter[PlayerPadChan[port]] = JetSkis[PlayerPadChan[port]].character;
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

// fabricated
static inline s32 MultiplayerCountReadyPlayers(void) {
    s32 i;
    s32 n;

    for (i = n = 0; i < 4; i++) {
        if (MultiplayerCharSelectPlayerState[i] == 2) {
            n++;
        }
    }
    return n;
}

// The multiplayer character select: each player picks a character, customizes it and readies up. When at least
// two players are ready a countdown starts; when it ends, or when every player is ready, the ready players go on
// to the course select. Players whose controller was unplugged are reset.
// The ready players' choices are moved to the first jet skis, so that they become players 1 to n: that code is
// written out three times with the function's own counters (the third swaps the roles of i and n).
void MultiplayerCharacterSelectUpdate(void) {
    s32 used[4] = { 0 };
    s32 i;
    s32 ready;
    s32 j;
    s32 n;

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
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        NextMenu = 4;
        GameKind.numCharacters = GameKind.numPlayers;
        AssignCpuCharacters(GameKind.numPlayers);
    } else if (MenuTransitionState == 6) {
        NextMenu = BackMenu;
        MultiplayerActiveControllerBitfield = 0;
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
                    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
                    s32 state[4];

                    MenuExitDelay = 1;
                    MenuTransitionState = 2;
                    memcpy(JetSkisMenuSnapshot, JetSkis, sizeof(JetSkisMenuSnapshot));
                    MultiplayerCharSelectUseSnapshot = 1;
                    for (i = 0; i < 4; i++) {
                        state[i] = MultiplayerCharSelectPlayerState[i];
                    }
                    for (i = n = 0; i < 4 && n < ready; i++) {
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
                    GameKind.numPlayers = ready;
                    LoadMenuTPL(&NextMenuSpritePtr, "MENUCRS.TPL");
                    return;
                }
            }
        }
        MenuArrowBlinkUpdate();
        if (GameStateTimer - SavedGameStateTimer >= 10.0f) {
            s32 state[4];

            ready = MultiplayerCountReadyPlayers();
            if (ready < 2) {
                SavedGameStateTimer = GameStateTimer;
                MultiplayerCharSelectCountdownActive = 0;
                return;
            }
            MenuExitDelay = 1;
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
            for (i = 0; i < 4; i++) {
                state[i] = MultiplayerCharSelectPlayerState[i];
            }
            for (i = n = 0; i < 4 && n < ready; i++) {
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
            u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
            s32 state[4];

            MenuExitDelay = 1;
            MenuTransitionState = 2;
            memcpy(JetSkisMenuSnapshot, JetSkis, sizeof(JetSkisMenuSnapshot));
            MultiplayerCharSelectUseSnapshot = 1;
            for (i = 0; i < 4; i++) {
                state[i] = MultiplayerCharSelectPlayerState[i];
            }
            for (n = i = 0; n < 4 && i < ready; n++) {
                if (state[n] == 2) {
                    i++;
                    for (j = 0; j < n; j++) {
                        if (state[j] != 2) {
                            JetSkis[j].character = JetSkis[n].character;
                            JetSkis[j].customColorIdx = JetSkis[n].customColorIdx;
                            JetSkis[j].looseTight = JetSkis[n].looseTight;
                            JetSkis[j].accelSpeed = JetSkis[n].accelSpeed;
                            state[j] = 2;
                            state[n] = 0;
                            break;
                        }
                    }
                }
            }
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
            if (MultiplayerCharSelectPlayerState[PlayerPadChan[i]] == 0) {
                MultiplayerCharacterSelectPickCharacter(i);
            } else if (MultiplayerCharSelectPlayerState[PlayerPadChan[i]] == 1) {
                MultiplayerCharacterSelectCustomize(i);
            } else if (MultiplayerCharSelectPlayerState[PlayerPadChan[i]] == 2) {
                MultiplayerCharacterSelectWaitReady(i);
            }
        }
        ResetControllerAssignments();
    }
}

#include "wrMainMenuData3.h"

// TODO: labelX/labelY load into swapped registers (r0/r4), though the colorX/colorY call has the same shape and
// matches. No change from: rewrite_search, the scalars' declaration order, f32 casts, the permuter (200 s).
// mwcc_explain: the labelY[port] value numbered before labelX[port]'s (among the IR's objects) gives both registers,
// and mwcc_whatif finds no optimizer decision. An inline `(s32 x, s32 y)` wrapper of the call creates y's temp
// first, but loads it first too (7 lines).
// Lead: the arguments that contain a call are evaluated before the others, last to first
// (evaluate_hascall_arguments_reverse in FunctionCalls.c), which would number labelY first, but the asm has no call.
// A local for labelX (15 masked), for labelY (7), or both (12) don't help.
// No change either: an inline (xs, ys, port) drawing the label (and the color) sprite, *(labelX + port),
// port[labelX]; swapping the labelX/labelY declarations moves the arrays but not the registers.
// Nor an inline taking (s32 y, s32 x), an f32 cast on only one argument; an inline taking (f32 x, f32 y) (11) or
// (Sprite*, x, y) (6) is worse. The annealing search moves only labelY's load, numbered right after the
// 0x43300000 constant or JetSkis[port]'s address, values of the function's first statements.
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

    CurrentMenuSpritePtr->descriptor = MultiplayerCharNameDescriptors[JetSkis[port].character];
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

// fabricated: x must be the local of an inline, so that its copy merges with the step by 20 and starts as a
// plain load of xs[port], and ys[port] must be read after the row tests.
static inline void DrawMultiplayerSelectedSwatch(s32 port, s32 i, s32* xs, s32* ys) {
    s32 x = xs[port] + i * 20;
    f32 scale;

    if (MultiplayerCustomizeCursorRow[port] == 0) {
        if (MultiplayerCharSelectPlayerState[port] < 2) {
            scale = 0.7f + 0.3f * MenuArrowTransparencyVal;
            DrawSpriteScaledCenteredTinted(CurrentMenuSpritePtr, x, ys[port], scale, scale);
        } else {
            DrawSpriteTinted(CurrentMenuSpritePtr, x, ys[port]);
        }
    } else {
        DrawSpriteTinted(CurrentMenuSpritePtr, x, ys[port]);
    }
}

// The four custom color swatches of one player on the multiplayer character select; the selected one pulses while
// the player is on the color row.
void DrawMultiplayerCustomColorSwatches(s32 port) {
    s32 xs[4] = { 194, 504, 194, 504 };
    s32 ys[4] = { 142, 142, 322, 322 };
    s32 i;
    PAD_STACK(12);

    for (i = 0; i < 4; i++) {
        if (i == JetSkis[port].customColorIdx) {
            CurrentMenuSpritePtr->descriptor = 27;
            if (MultiplayerCharSelectUseSnapshot != 0) {
                CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[JetSkisMenuSnapshot[port].character][i];
            } else {
                CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[JetSkis[port].character][i];
            }
            DrawMultiplayerSelectedSwatch(port, i, xs, ys);
        } else {
            CurrentMenuSpritePtr->descriptor = 27;
            if (MultiplayerCharSelectUseSnapshot != 0) {
                CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[JetSkisMenuSnapshot[port].character][i];
            } else {
                CurrentMenuSpritePtr->color1 = CustomColorSwatchColors[JetSkis[port].character][i];
            }
            DrawSpriteScaledCenteredTinted(CurrentMenuSpritePtr, xs[port] + i * 20, ys[port], 0.7f, 0.7f);
        }
    }
}

// TODO: frame-only, 0x18 bytes short.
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
        CurrentMenuSpritePtr->descriptor = MultiplayerCharNameDescriptors[JetSkisMenuSnapshot[port].character];
    } else {
        CurrentMenuSpritePtr->descriptor = MultiplayerCharNameDescriptors[JetSkis[port].character];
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
                CurrentMenuSpritePtr->color1 = MenuPulseColor();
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
            CurrentMenuSpritePtr->color1 = MenuPulseColor();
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
            CurrentMenuSpritePtr->color1 = MenuPulseColor();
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

// The multiplayer character select: a panel per player, and an empty frame for each controller that isn't playing.
// TODO: buf[44] is sized from the frame.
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
    if (GameKind.multiplayerStunt != 0) {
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

#include "wrMainMenuData4.h"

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
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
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
        MenuExitDelay = 1;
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
    f32 t;

    Setup2DRenderState();
    CurrentMenuSpritePtr->descriptor = CurrentMenuSpritePtr->texNumDescriptors - 1;
    CurrentMenuSpritePtr->alpha = 255;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 0.0f);
    if (MenuTransitionState == 1) {
        MenuArrowBlinkUpdate();
        CurrentMenuSpritePtr->alpha = MenuArrowBlinkAlpha;
        CurrentMenuSpritePtr->descriptor = GameKind.numPlayers - 1;
    } else if (MenuTransitionState == 2) {
        t = 10.0f * GameStateTimer;
        blink = t;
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
    if (GameKind.kind == 3 && GameKind.multiplayerStunt == 1) {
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
    MenuItemsHighlightInit(CourseIconAnims, 10, state->courseSelection);
    MenuItemsHighlightInit(WeatherIconAnims, 10, WeatherOrRaceIndex);
    MenuItemsHighlightInit(&CourseTitleAnim, 1, state->courseSelection);
    CourseTitleAnim.unk16 = state->courseSelection;
    CourseTitleAnim.state = 3;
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
        MenuItemsTransitionInUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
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
        MenuItemsTransitionOutUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
    } else if (MenuTransitionState == 2) {
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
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
            GameStateAfterTransition = 9;
            GameKind.course = CourseMenuOrder[state->courseSelection];
            MenuShakeWaterPending = 1;
            ScreenTransitionFlags = 0xC0000000;
            MenuTransitionState = 7;
            NextMenu = -1;
            MenuFadeAlpha = 255;
            SpriteScale = 1.0f;
            FadeOutMusic(15);
            return;
        }
        if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && 1.0f == MenuFadeInPulseValues[10] && WeatherOrRaceIndex == 0 &&
            MenuEnteredFromPause == 0) {
            PlaySfx(0x17, 0x7F, 0x40);
            WentForwardBackwardInMenus = 2;
            MenuTransitionState = 9;
            CharToCourseTransitionVal = 0.0f;
            CharCourseSlideTransition = 1;
            CourseFrameSlideIdx = 19;
            CourseFrameSlideStep = -1;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        THPMovieUpdate();
        if (WeatherOrRaceIndex < NumCoursesForMode - 2) {
            if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
                MenuShakeWaterPending = 1;
                SavedGameStateTimer = GameStateTimer;
                if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                    if (CourseSelectCycleCourse(-1) != 0) {
                        MenuShakeWaterPending = 1;
                        MenuMovieStartFadeOut();
                    }
                } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                    if (CourseSelectCycleCourse(1) != 0) {
                        MenuShakeWaterPending = 1;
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
        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(WeatherIconAnims, 10, WeatherOrRaceIndex, -1);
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
        if (weather == CourseVariantFiles[course][i].weatherType && CourseVariantUnlocked[course][i] == 1) {
            return 1;
        }
    }
    return 0;
}

void CourseSelectCycleWeather(s16 dir) {
    s32 prev;
    CourseSelectDifficultyState* state;
    s32 tries;

    tries = 0;
    prev = WeatherOrRaceIndex;
    state = &CourseSelectStates[GameKind.difficulty];
    WeatherOrRaceIndex = WeatherOrRaceIndex + dir;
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
        MenuItemsTransitionInUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
        MenuItemsTransitionInUpdateMaybe(WeatherIconAnims, 10, WeatherOrRaceIndex);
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
        MenuItemsTransitionOutUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
        weather = WeatherOrRaceIndex;
        if (CharToCourseTransitionVal < 30.0) {
            if (1.0f == CharToCourseTransitionVal) {
                WeatherIconAnims[weather].shakeWaterPending = 1;
            }
            WeatherIconAnims[weather].progress = 0.1f * CharToCourseTransitionVal;
            WeatherIconAnims[weather].value = 0.75f + 0.25f * ((30.0f - CharToCourseTransitionVal) / 30.0f);
        }
    } else if (MenuTransitionState == 2) {
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        if (MenuEnteredFromPause == 1) {
            MenuEnteredFromPause = 0;
        }
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
    } else {
        MenuArrowBlinkUpdate();
        if (ButtonDownBitfield[0] & PAD_BUTTON_A) {
            if (CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0 &&
                HasUnlockedCourseVariantForWeatherMaybe(CourseMenuOrder[state->courseSelection]) != 0) {
                s16 courseWeather = CourseVariantPerRace[CourseMenuOrder[state->courseSelection]][WeatherOrRaceIndex];

                // The ghost saved for this course, difficulty and weather: the first A press asks whether to race it.
                IsGhostDataLoadedMaybe = 0;
                if (LoadedGhostCourseId == CourseMenuOrder[state->courseSelection] && GameKind.difficulty == LoadedGhostDifficulty &&
                    courseWeather == LoadedGhostWeather) {
                    if (GhostPromptActive > 0) {
                        PlaySfx(0xCC, 0x7F, 0x40);
                        IsGhostDataLoadedMaybe = GhostPromptYes;
                        GameKind.course = CourseMenuOrder[state->courseSelection];
                        MenuShakeWaterPending = 1;
                        ScreenTransitionFlags = 0xC0000000;
                        GameStateAfterTransition = 9;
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
                MenuShakeWaterPending = 1;
                ScreenTransitionFlags = 0xC0000000;
                GameStateAfterTransition = 9;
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
                CharCourseSlideTransition = 1;
                CourseFrameSlideIdx = 19;
                CourseFrameSlideStep = -1;
                MenuEnteredFromPause = 0;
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
                MenuShakeWaterPending = 1;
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
                MenuShakeWaterPending = 1;
                lbl_806917C0 = 1;
                lbl_806917C4 = 0.0f;
                if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                    if (CourseSelectCycleCourse(-1) != 0) {
                        MenuShakeWaterPending = 1;
                        WeatherOrRaceIndex = 0;
                        MenuMovieStartFadeOut();
                    }
                } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                    if (CourseSelectCycleCourse(1) != 0) {
                        MenuShakeWaterPending = 1;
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
        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(WeatherIconAnims, 10, WeatherOrRaceIndex, -1);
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
        MenuItemsTransitionInUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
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
        MenuItemsTransitionOutUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
    } else if (MenuTransitionState == 2) {
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        if (MenuEnteredFromPause == 1) {
            MenuEnteredFromPause = 0;
        }
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
    } else {
        MenuArrowBlinkUpdate();
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0) {
            PlaySfx(0xCC, 0x7F, 0x40);
            GameKind.course = CourseMenuOrder[state->courseSelection];
            MenuShakeWaterPending = 1;
            ScreenTransitionFlags = 0xC0000000;
            GameStateAfterTransition = 9;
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
            CharCourseSlideTransition = 1;
            CourseFrameSlideIdx = 19;
            CourseFrameSlideStep = -1;
            MenuEnteredFromPause = 0;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        THPMovieUpdate();
        if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            SavedGameStateTimer = GameStateTimer;
            MenuShakeWaterPending = 1;
            lbl_806917C0 = 1;
            lbl_806917C4 = 0.0f;
            if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                if (CourseSelectCycleCourse(-1) != 0) {
                    MenuShakeWaterPending = 1;
                    MenuMovieStartFadeOut();
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                if (CourseSelectCycleCourse(1) != 0) {
                    MenuShakeWaterPending = 1;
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
        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(WeatherIconAnims, 10, WeatherOrRaceIndex, -1);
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
        MenuItemsTransitionInUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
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
        MenuItemsTransitionOutUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
    } else if (MenuTransitionState == 2) {
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        GameKind.course = CourseMenuOrder[state->courseSelection];
        NextGameState = RACE_STATE;
        NextMenu = -1;
    } else if (MenuTransitionState == 6 || MenuTransitionState == 11) {
        if (MenuEnteredFromPause == 1) {
            MenuEnteredFromPause = 0;
        }
        NextMenu = BackMenu;
        MenuFadeAlpha = 255;
        SpriteScale = 1.0f;
    } else {
        MenuArrowBlinkUpdate();
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0) {
            PlaySfx(0xCC, 0x7F, 0x40);
            GameKind.course = CourseMenuOrder[state->courseSelection];
            MenuShakeWaterPending = 1;
            ScreenTransitionFlags = 0xC0000000;
            GameStateAfterTransition = 9;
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
            CharCourseSlideTransition = 1;
            CourseFrameSlideIdx = 19;
            CourseFrameSlideStep = -1;
            MenuEnteredFromPause = 0;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        THPMovieUpdate();
        if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            SavedGameStateTimer = GameStateTimer;
            MenuShakeWaterPending = 1;
            lbl_806917C0 = 1;
            lbl_806917C4 = 0.0f;
            if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                if (CourseSelectCycleCourse(-1) != 0) {
                    MenuShakeWaterPending = 1;
                    MenuMovieStartFadeOut();
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                if (CourseSelectCycleCourse(1) != 0) {
                    MenuShakeWaterPending = 1;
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
        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(WeatherIconAnims, 10, WeatherOrRaceIndex, -1);
    }
}

// TODO: 2 lines left: the original loads the 0.0f for lbl_806917C4 right after THPMovieUpdate, before the A test,
// and keeps it in f0 to the store. Ours loads it at the store. The IR has a plain float constant there, so the original
// had something else in that block: a float local is constant-propagated (7 lines), as an f64 too (9).
// No change (2): a `const f32` or `static const f32` local, `= 0` for `= 0.0f`. mwcc_whatif finds no decision that
// moves the load (no reversal gets closer), and no other 0.0f is used after THPMovieUpdate for a CSE to hoist.
// A float constant is never an IR common subexpression (IroSubable), and the backend moves code only out of loops
// (COptimizer_Level4), so the original's block had a 0.0f value of its own; a `zero` local also assigned for
// MenuArrowTransparencyVal (two definitions) is still propagated (2). A float local keeps an 8-byte slot (7).
// The `kind` pointer is what keeps &GameKind in a register across the joins after MenuMovieStartFadeOut (35 to 7):
// the multiplayerStunt reads must go through it, the difficulty ones must not (their &GameKind.difficulty is a CSE).
// `buttons` is assigned after THPMovieUpdate (where the original computes the address) and read only by the inner tests:
// the outer A, B and LEFT/RIGHT tests read ButtonDownBitfield[0] like the other course select updates, which shares
// one load between them (7 to 2). Both pointers are used for only some accesses: no other evidence for them.
// A dead expression after THPMovieUpdate whose 0.0f load backend value numbering could reuse at the store, like
// PickWeatherVariantPerCourse's dead reads, doesn't: compares or sums with 0.0f, alone or as a table index, are
// deleted by the IR with their constant (2).
void CourseSelectMultiplayerUpdate(void) {
    GameKindInfo* kind = &GameKind;
    CourseSelectDifficultyState* state = &CourseSelectStates[kind->difficulty];
    s32* buttons;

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
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 1;
        }
    } else if (MenuTransitionState == 5) {
        kind->course = CourseMenuOrder[state->courseSelection];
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
        buttons = ButtonDownBitfield;
        if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && CourseInDifficulty[CourseMenuOrder[state->courseSelection]] != 0) {
            PlaySfx(0xCC, 0x7F, 0x40);
            if (kind->multiplayerStunt == 1) {
                VersusStuntMode = 3;
                GameKind.difficulty = CourseFirstDifficulty[CourseMenuOrder[state->courseSelection]];
                CourseSelectStates[GameKind.difficulty].courseSelection = state->courseSelection;
                kind->course = CourseMenuOrder[state->courseSelection];
                MenuShakeWaterPending = 1;
                ScreenTransitionFlags = 0xC0000000;
                GameStateAfterTransition = 9;
                MenuTransitionState = 7;
                NextMenu = -1;
                MenuFadeAlpha = 255;
                SpriteScale = 1.0f;
                FadeOutMusic(15);
            } else if (HasUnlockedCourseVariantForWeatherMaybe(CourseMenuOrder[state->courseSelection]) != 0) {
                kind->course = CourseMenuOrder[state->courseSelection];
                MenuShakeWaterPending = 1;
                ScreenTransitionFlags = 0xC0000000;
                GameStateAfterTransition = 9;
                MenuTransitionState = 7;
                NextMenu = -1;
                MenuFadeAlpha = 255;
                SpriteScale = 1.0f;
                FadeOutMusic(15);
            }
            return;
        }
        if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(0x17, 0x7F, 0x40);
            MenuTransitionState = 4;
            WentForwardBackwardInMenus = 2;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENUMCHR.TPL");
            return;
        }
        if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            MenuShakeWaterPending = 1;
            SavedGameStateTimer = GameStateTimer;
            lbl_806917C0 = 1;
            lbl_806917C4 = 0.0f;
            if (*buttons & PAD_BUTTON_LEFT) {
                if (CourseSelectCycleCourse(-1) != 0) {
                    MenuShakeWaterPending = 1;
                    WeatherOrRaceIndex = 0;
                    MenuMovieStartFadeOut();
                    if (kind->multiplayerStunt == 1) {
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
                    MenuShakeWaterPending = 1;
                    WeatherOrRaceIndex = 0;
                    MenuMovieStartFadeOut();
                    if (kind->multiplayerStunt == 1) {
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
        if (kind->multiplayerStunt == 0) {
            if (*buttons & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
                MenuShakeWaterPending = 1;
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
        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(WeatherIconAnims, 10, WeatherOrRaceIndex, -1);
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
        MenuItemsTransitionInUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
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
        MenuItemsTransitionOutUpdateMaybe(CourseIconAnims, 10, state->courseSelection);
    } else if (MenuTransitionState == 2) {
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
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
            MenuShakeWaterPending = 1;
            ScreenTransitionFlags = 0xC0000000;
            GameStateAfterTransition = 9;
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
            CharCourseSlideTransition = 1;
            CourseFrameSlideIdx = 19;
            CourseFrameSlideStep = -1;
            if (MenuMovieState != 0 && MenuMovieState != 9) {
                MenuMovieStartFadeOut();
            }
            LoadMenuTPL(&NextMenuSpritePtr, "MENU1CHR.TPL");
            return;
        }
        THPMovieUpdate();
        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, 0x1A);
        MenuItemsHighlightUpdate(WeatherIconAnims, 10, WeatherOrRaceIndex, -1);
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
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, CourseIconAnims[i].value);
                CurrentMenuSpritePtr->descriptor = 50;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, CourseIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->alpha = 120;
            } else if (state->champCourseRaced[CourseMenuOrder[i]] != 1 && CourseIconAnims[i].state != 0) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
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
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, CourseIconAnims[i].value);
                CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, CourseIconAnims[i].value);
                if (ChampionshipCourseRank[CourseMenuOrder[i]] == -3) {
                    CurrentMenuSpritePtr->descriptor = 78;
                } else if (ChampionshipCourseRank[CourseMenuOrder[i]] == -2) {
                    CurrentMenuSpritePtr->descriptor = 77;
                } else {
                    CurrentMenuSpritePtr->descriptor = RankDescriptors[ChampionshipCourseRank[CourseMenuOrder[i]]];
                }
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                DrawSpriteScaledCentered(CurrentMenuSpritePtr, xs[n] + 6, y, CourseIconAnims[i].value,
                                         CourseIconAnims[i].value);
            }
            n++;
        }
    }
    for (i = n = 0; i < 10 && n < NumCoursesForMode; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (CourseIconAnims[i].state == 0) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                if (CourseIconAnims[i].shakeWaterPending != 0) {
                    ShakeWaveBGWater(xs[n] + 35, 404, 45, 100);
                    CourseIconAnims[i].shakeWaterPending = 0;
                }
            }
            n++;
        }
    }
}

static s16 ExhibitionCourseIconX[1] = { 370 }; // .sdata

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
    } else if (GameKind.kind == 4 || (GameKind.kind == 3 && GameKind.multiplayerStunt == 1)) {
        xs = CourseIconXFreeRoam;
    } else {
        if (GameKind.difficulty == 0) {
            if (GameKind.kind == 3 && GameKind.multiplayerStunt == 1) {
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
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, CourseIconAnims[i].value);
                CurrentMenuSpritePtr->descriptor = 50;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, 0.0f, CourseIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->alpha = 120;
            } else if (CourseIconAnims[i].state != 0) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                if (CourseInDifficulty[CourseMenuOrder[i]] == 0) {
                    CurrentMenuSpritePtr->descriptor = 50;
                    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                            CourseIconAnims[i].value);
                } else {
                    CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                            CourseIconAnims[i].value);
                }
            }
            n++;
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    for (i = n = 0; i < 10 && n < NumCoursesForMode; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (CourseInDifficulty[CourseMenuOrder[i]] != 0 && CourseIconAnims[i].state == 0) {
                CurrentMenuSpritePtr->descriptor = 45;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = CourseIconDescriptors[i][0];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, xs[n], 369, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                if (CourseIconAnims[i].shakeWaterPending != 0) {
                    ShakeWaveBGWater(xs[n] + 35, 404, 45, 100);
                    CourseIconAnims[i].shakeWaterPending = 0;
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

// TODO: `u8 _[4]` stands for an unused 4-byte local that the original has above `waves`, like the two fade variants.
// A `u32 color` there, assigned the pulse color and then stored to color1, fills it too (same count, here and in
// the fade-out), but nothing else points to it.
// The championship's day table: one row per race with its weather, the points of the races run so far, the
// selected race's waves and title, the total and the points needed to qualify.
void DrawChampionshipDayWeatherTable(void) {
    s32 total;
    s16 i;
    s16 weatherY;
    s16 frameY;
    s16 rowY;
    s16 iconX;
    s16 frameX;
    s32 labelX;
    s32 pointsX;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    s16 waves;
    s16 weather;
    char buf[48];
    s32 left;

    total = 0;
    SetFont(8);
    pointsX = 159;
    iconX = 136;
    frameX = 42;
    labelX = 43;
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
            if (ChampionshipCourseRank[ChampionshipRaceCourse[i]] < 0 || ChampionshipRaceCourse[i] < 0) {
                DrawTextRightAligned(159, rowY - 8, -1, "0");
                CurrentMenuSpritePtr->descriptor = 82;
                DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
            } else {
                total += ChampionshipPointsPerRank[ChampionshipCourseRank[ChampionshipRaceCourse[i]]];
                sprintf(buf, "%d", ChampionshipPointsPerRank[ChampionshipCourseRank[ChampionshipRaceCourse[i]]]);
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
    frameX = 42;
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

// TODO: 28 lines off, all in the first loop's preheader, the same as the fade-out.
// It is the colouring after the spill round (11 colours): the address of the three DayTableFirst*Y entries is
// coloured after the reloads of x, so it gets r4 and they r3, where the original has the reverse; with the original's
// registers the second scheduling gives the original's order (mwcc_sched).
// A replay of that colouring gives the original's registers when the address interferes with one more value (x + 43,
// rowY, or a `lis` of the loop's constants defined while it is live) or the reload for x + 42 with one fewer (x + 136
// computed after it): a scheduling before colouring that issues the hoisted code earlier, as mwcc_whatif's picks say.
// `total = 0;` after SetFont gives 16 (the same in the fade-out), but the original sets it at the top.
// Every order of the setup statements, every single move of a declaration, `iconX + x`, literal offsets at any call,
// the increments in other orders, a for-init, and other types of total, i, weatherY, labelX, pointsX are no better.
// `x + iconX` at each call, with iconX as in DrawChampionshipDayWeatherTable, took it from 42 to 28 (hoisted
// sums); `iconX = x + 136` before the loop for any of the three is worse, as are s16 x, the setup statements in
// other orders and every rewrite_search candidate.
// mwcc_whatif --greedy gives every register with two first-pass picks reversed: the lis of ChampionshipRaceCourse
// before the GameKind chain (on the critical path in ours), and x + 136 before ChampionshipRaceCourse's addi at a
// tie of generation order; the IR always puts the strength-reduced pointers' starts before the hoisted sums, so
// the original's first-pass graph differs (a longer critical path elsewhere, or a shorter GameKind chain).
// The sums set before the loop (all three, s16 or s32), `x + iconX - 18` for x + 118, a while loop, the Y loads
// before the constants and s32 iconX/frameX with total before the loop are no better (variants ledger).
// Every first-pass pick that mwcc_whatif --kinds sched --alts finds closer passes over a node of the GameKind chain,
// the preheader's critical path, never a tie: the original's preheader has the same instructions and data edges, so
// its first pass had a node or edge that the final code lost (a coalesced copy, a peephole removal).
// `total = 0;` after SetFont leaves the first pass's order as it is: it only shortens total's live range.
// `iconX = 118;` before the second loop with `x + iconX`, as in DrawChampionshipDayWeatherTable, compiles the same;
// its `frameX = 42;` there too breaks the x + frameX CSE (157). x set by a ternary, a default, or the test inverted,
// and each constant set before SetFont or before the if, are no better.
// Shared code as a static inline with parameters (melee's copies that coalesce) is worse in every shape tried: the
// past-row sprites (91), the future-row branch (42), the points with buf passed in (96), the slide x (50), and the
// whole first loop (167, frame); the last gives the first 11 preheader lines only by moving total's definition into
// the preheader as a parameter copy, as `total = 0;` there does.
// `step` gives the original's unused slot above x, as in the weather fade-ins (DrawStuntModeCourseSelectWeatherFadeIn).
// DrawChampionshipDayWeatherTable while the course select fades in: the left column slides in and the
// points fade in.
void DrawChampionshipDayWeatherTableFadeIn(void) {
    s32 total;
    s16 i;
    s16 weatherY;
    s16 frameY;
    s16 rowY;
    s16 iconX;
    s16 frameX;
    s32 labelX;
    s32 pointsX;
    s32 x;
    s32 step;
    s16 waves;
    s16 weather;
    char buf[48];
    s32 left;

    total = 0;
    if (CharToCourseTransitionVal < 80.0f) {
        step = (s32)CharToCourseTransitionVal;
        x = WeatherIconSlideX[step - 70];
    } else {
        x = 0;
    }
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
            DrawSpriteTinted(CurrentMenuSpritePtr, x + iconX, weatherY);
            CurrentMenuSpritePtr->descriptor = 87;
            DrawSpriteUntinted(CurrentMenuSpritePtr, x + frameX, frameY);
            CurrentMenuSpritePtr->color1 = 0x7392FFFF;
            CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, x + labelX, rowY);
            if (CharToCourseTransitionVal > 30.0f) {
                MenuFadeAlpha = MenuFadeInOutVar;
                if (ChampionshipCourseRank[ChampionshipRaceCourse[i]] < 0 || ChampionshipRaceCourse[i] < 0) {
                    DrawTextRightAligned(159, rowY - 8, -1, "0");
                    CurrentMenuSpritePtr->descriptor = 82;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
                } else {
                    total += ChampionshipPointsPerRank[ChampionshipCourseRank[ChampionshipRaceCourse[i]]];
                    sprintf(buf, "%d", ChampionshipPointsPerRank[ChampionshipCourseRank[ChampionshipRaceCourse[i]]]);
                    DrawTextRightAligned(159, rowY - 8, -1, buf);
                    CurrentMenuSpritePtr->descriptor = 82;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
                }
                MenuFadeAlpha = 255;
            }
        } else if (i > WeatherOrRaceIndex) {
            if (i == WeatherOrRaceIndex + 1 || i == WeatherOrRaceIndex + 2) {
                CurrentMenuSpritePtr->descriptor = DayTableWeatherDescriptors[weather];
                DrawSpriteUntinted(CurrentMenuSpritePtr, x + iconX, weatherY);
            } else {
                CurrentMenuSpritePtr->descriptor = 60;
                CurrentMenuSpritePtr->alpha = 100;
                DrawSpriteUntinted(CurrentMenuSpritePtr, x + iconX, weatherY);
                CurrentMenuSpritePtr->alpha = 255;
            }
            if (i == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 88;
                DrawSpriteUntinted(CurrentMenuSpritePtr, x + frameX, frameY);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = 89;
                DrawSpriteUntinted(CurrentMenuSpritePtr, x + frameX, frameY);
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, x + labelX, rowY);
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
            DrawSpriteUntinted(CurrentMenuSpritePtr, x + frameX, frameY);
            CurrentMenuSpritePtr->color1 =
                ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, x + labelX, rowY);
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

// TODO: 28 lines off, the same preheader colouring as DrawChampionshipDayWeatherTableFadeIn (see its TODO); the
// same first-pass pick takes it to 9 masked, and `total = 0;` after SetFont (16) and `iconX = 118;` (no change) do
// the same here.
// `u8 _[4]` stands for the unused 4-byte local above `waves`, as in DrawChampionshipDayWeatherTable.
// `step = t; if (10 - step < 0)` matches too (t's slot, the two conversions), but DrawWeatherSelectorFadeOut,
// with the same slide code, has no slot for t.
// DrawChampionshipDayWeatherTable while the course select fades out: the left column slides out and the
// points fade out.
void DrawChampionshipDayWeatherTableFadeOut(void) {
    f32 t;
    s32 total;
    s16 i;
    s16 weatherY;
    s16 frameY;
    s16 rowY;
    s16 iconX;
    s16 frameX;
    s32 labelX;
    s32 pointsX;
    s32 x;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    s16 waves;
    s16 weather;
    char buf[48];
    s32 left;
    s32 step;

    total = 0;
    if (CharToCourseTransitionVal > 60.0f) {
        t = CharToCourseTransitionVal - 60.0f;
        step = (s32)t;
        if (10 - (s32)t < 0) {
            x = WeatherIconSlideX[0];
        } else {
            x = WeatherIconSlideX[10 - step];
        }
    } else {
        x = 0;
    }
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
            DrawSpriteTinted(CurrentMenuSpritePtr, x + iconX, weatherY);
            CurrentMenuSpritePtr->descriptor = 87;
            DrawSpriteUntinted(CurrentMenuSpritePtr, x + frameX, frameY);
            CurrentMenuSpritePtr->color1 = 0x7392FFFF;
            CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, x + labelX, rowY);
            if (CharToCourseTransitionVal < 60.0f) {
                MenuFadeAlpha = MenuFadeInOutVar;
                if (ChampionshipCourseRank[ChampionshipRaceCourse[i]] < 0 || ChampionshipRaceCourse[i] < 0) {
                    DrawTextRightAligned(159, rowY - 8, -1, "0");
                    CurrentMenuSpritePtr->descriptor = 82;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
                } else {
                    total += ChampionshipPointsPerRank[ChampionshipCourseRank[ChampionshipRaceCourse[i]]];
                    sprintf(buf, "%d", ChampionshipPointsPerRank[ChampionshipCourseRank[ChampionshipRaceCourse[i]]]);
                    DrawTextRightAligned(159, rowY - 8, -1, buf);
                    CurrentMenuSpritePtr->descriptor = 82;
                    DrawSpriteUntinted(CurrentMenuSpritePtr, pointsX, rowY + 8);
                }
                MenuFadeAlpha = 255;
            }
        } else if (i > WeatherOrRaceIndex) {
            if (i == WeatherOrRaceIndex + 1 || i == WeatherOrRaceIndex + 2) {
                CurrentMenuSpritePtr->descriptor = DayTableWeatherDescriptors[weather];
                DrawSpriteUntinted(CurrentMenuSpritePtr, x + iconX, weatherY);
            } else {
                CurrentMenuSpritePtr->descriptor = 60;
                CurrentMenuSpritePtr->alpha = 100;
                DrawSpriteUntinted(CurrentMenuSpritePtr, x + iconX, weatherY);
                CurrentMenuSpritePtr->alpha = 255;
            }
            if (i == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 88;
                DrawSpriteUntinted(CurrentMenuSpritePtr, x + frameX, frameY);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = 89;
                DrawSpriteUntinted(CurrentMenuSpritePtr, x + frameX, frameY);
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, x + labelX, rowY);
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
            DrawSpriteUntinted(CurrentMenuSpritePtr, x + frameX, frameY);
            CurrentMenuSpritePtr->color1 =
                ((s32)(255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 24) |
                ((s32)(200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 16) |
                ((s32)(0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal) << 8) | 0xFF;
            if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
                CurrentMenuSpritePtr->descriptor = 28;
            } else {
                CurrentMenuSpritePtr->descriptor = DayTableRaceDescriptors[i];
            }
            DrawSpriteTinted(CurrentMenuSpritePtr, x + labelX, rowY);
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

// weatherIdx is s32, not u8: CourseSelectCycleWeather passes WeatherOrRaceIndex with no clrlwi, and the weather
// selectors pass their s16 i sign-extended (the extsh of the compare with WeatherOrRaceIndex).
s32 IsWeatherAvailableForCourse(s32 course, s32 weatherIdx) {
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
        if (weather == CourseVariantFiles[course][i].weatherType && CourseVariantUnlocked[course][i] == 1) {
            return 1;
        }
    }
    return 0;
}

// The original converts the ghost icon's x (53) to float at run time and keeps it in a stack slot, so it is a
// variable there.
// The weather list of the course select: the unselected weathers first, then the selected one, with the ghost icon
// next to the weather that the saved ghost was raced in.
void DrawWeatherSelector(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 i;
    s16 courseWeather;
    s32 ghostX = 53;
    s16 r, g, b;

    for (i = 0; i < 5; i++) {
        if (i != WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 23, WeatherSelectorIconY[i], WeatherIconAnims[i].progress,
                                        WeatherIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 1.0f == WeatherIconAnims[i].value ? 0xFFC800FF : 0x5EFF5EFF;
                CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, 110, WeatherSelectorLabelY[i],
                                              WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                courseWeather = CourseVariantPerRace[CourseMenuOrder[state->courseSelection]][i];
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
                                              WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, 110, WeatherSelectorLabelY[i],
                                              WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
            }
        }
    }
    for (i = 0; i < 5; i++) {
        if (i == WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 23, WeatherSelectorIconY[i], WeatherIconAnims[i].progress,
                                        WeatherIconAnims[i].value);
                r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
                courseWeather = CourseVariantPerRace[CourseMenuOrder[state->courseSelection]][WeatherOrRaceIndex];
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
                                              WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xE6E6E6FF;
            }
            CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
            DrawSpriteTinted(CurrentMenuSpritePtr, 110, WeatherSelectorLabelY[i]);
            if (WeatherIconAnims[i].shakeWaterPending != 0) {
                ShakeWaveBGWater(58, WeatherSelectorIconY[i] + 35, 45, 100);
                WeatherIconAnims[i].shakeWaterPending = 0;
            }
        }
    }
    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
}

// The weather list sliding in from the left, with the labels fading in once the transition passes 30.
void DrawWeatherSelectorFadeIn(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 i;
    s16 courseWeather;
    s16 x;
    s32 ghostX;
    s16 r, g, b;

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
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i], WeatherIconAnims[i].progress,
                                        WeatherIconAnims[i].value);
                if (CharToCourseTransitionVal > 30.0f) {
                    MenuFadeAlpha = MenuFadeInOutVar;
                    CurrentMenuSpritePtr->color1 = 0x5EFF5EFF;
                    CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                    DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i],
                                                  WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                    courseWeather = CourseVariantPerRace[CourseMenuOrder[state->courseSelection]][i];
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
                                              WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                if (CharToCourseTransitionVal > 30.0f) {
                    MenuFadeAlpha = MenuFadeInOutVar;
                    CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                    DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i],
                                                  WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                    MenuFadeAlpha = 255;
                }
            }
        }
    }
    for (i = 0; i < 5; i++) {
        if (i == WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i], WeatherIconAnims[i].progress,
                                        WeatherIconAnims[i].value);
                r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0x282828FF;
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i],
                                              WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xE6E6E6FF;
            }
            if (CharToCourseTransitionVal > 30.0f) {
                MenuFadeAlpha = MenuFadeInOutVar;
                CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                DrawSpriteTinted(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i]);
                courseWeather = CourseVariantPerRace[CourseMenuOrder[state->courseSelection]][WeatherOrRaceIndex];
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

// The weather list sliding out to the left, with the labels fading out.
void DrawWeatherSelectorFadeOut(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 i;
    s16 courseWeather;
    s16 x;
    s32 ghostX;
    f32 t;
    s32 step;
    s16 r, g, b;

    if (CharToCourseTransitionVal > 60.0f) {
        t = CharToCourseTransitionVal - 60.0f;
        step = (s32)t;
        if (10 - (s32)t < 0) {
            x = WeatherIconSlideX[0];
        } else {
            x = WeatherIconSlideX[10 - step];
        }
    } else {
        x = 0;
    }
    ghostX = 53;
    for (i = 0; i < 5; i++) {
        if (i != WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i], WeatherIconAnims[i].progress,
                                        WeatherIconAnims[i].value);
                if (CharToCourseTransitionVal < 60.0f) {
                    MenuFadeAlpha = MenuFadeInOutVar;
                    CurrentMenuSpritePtr->color1 = 0x5EFF5EFF;
                    CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                    DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i],
                                                  WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                    courseWeather = CourseVariantPerRace[CourseMenuOrder[state->courseSelection]][i];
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
                                              WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                if (CharToCourseTransitionVal < 60.0f) {
                    MenuFadeAlpha = MenuFadeInOutVar;
                    CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                    DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i],
                                                  WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                    MenuFadeAlpha = 255;
                }
            }
        }
    }
    for (i = 0; i < 5; i++) {
        if (i == WeatherOrRaceIndex) {
            if (IsWeatherAvailableForCourse(CourseMenuOrder[state->courseSelection], i)) {
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i], WeatherIconAnims[i].progress,
                                        WeatherIconAnims[i].value);
                r = 255.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                g = 200.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                b = 0.0f * (1.0f - MenuArrowTransparencyVal) + 80.0f * MenuArrowTransparencyVal;
                CurrentMenuSpritePtr->color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;
            } else {
                CurrentMenuSpritePtr->color1 = 0x282828FF;
                CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[i];
                DrawSpriteScaledTintedOnWater(CurrentMenuSpritePtr, x + 23, WeatherSelectorIconY[i],
                                              WeatherIconAnims[i].progress, WeatherIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xE6E6E6FF;
            }
            if (CharToCourseTransitionVal < 60.0f) {
                MenuFadeAlpha = MenuFadeInOutVar;
                CurrentMenuSpritePtr->descriptor = WeatherSelectorLabelDescriptors[i];
                DrawSpriteTinted(CurrentMenuSpritePtr, x + 110, WeatherSelectorLabelY[i]);
                courseWeather = CourseVariantPerRace[CourseMenuOrder[state->courseSelection]][WeatherOrRaceIndex];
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
                MenuFadeAlpha = 255;
            }
        }
    }
    CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
}

// The weather and waves of the stunt mode course under the cursor, like GetCourseSfxEnvIdsMaybe_8009b9e0's
// stunt branch.
// fabricated: the callers that draw the weather fix their registers with it, and their frames keep its slots
// (the stunt course selects need the temp of `difficulty`, and the fade-out takes it from its padding).
// No caller reads waves, but without its store its callers stop matching, so the original wrote it too.
static inline void GetStuntModeCourseEnv(s16 difficulty, s16* waves, s16* weather) {
    CourseSelectDifficultyState* state = &CourseSelectStates[difficulty];
    s16 course = CourseMenuOrder[state->courseSelection];
    s16 variant = StuntCourseVariants[course][difficulty];
    *weather = CourseVariantFiles[course][variant].weatherType;
    *waves = CourseVariantFiles[course][variant].field4_0x3d;
}

// The weather icon and name of the stunt mode course under the cursor, while the course select is idle.
// fabricated: a static function that -inline auto expands into its two callers, the idle sibling of
// DrawStuntModeCourseSelectWeatherFadeIn. Its locals are the dead objects under CopyMovieFrame's in the callers'
// frames, in the reverse order of the fade-in's (as an inline's locals are laid out); the four course selects
// that draw the weather this way all match with it.
// TODO: `color` is a guess at the 4 bytes under waves; PAD_STACK_INLINED stands for the same 0x1a bytes as
// in the fade-ins.
static void DrawStuntModeCourseSelectWeather(void) {
    u32 color = 0xBEF7FEFF;
    s16 waves;
    s16 weather;
    PAD_STACK_INLINED(0x1a);

    GetStuntModeCourseEnv(GameKind.difficulty, &waves, &weather);
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 83.0f, 178.0f);
    CurrentMenuSpritePtr->color1 = color;
    CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
    DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
}

// TODO: the frames of the six weather fade functions are 0x20 bytes bigger than ours (the original's float
// conversion temps are at 0x30), and no local here explains it all: PAD_STACK stands in for the rest.
// In the fade-ins, `step` (propagated into the index, so it keeps a slot) gives the 4 bytes above waves that
// the Exhibition pair pins, and PAD_STACK(0x1a) the bytes below weather.
// The idle copies (DrawStuntModeCourseSelectWeather and its siblings) have the same bytes, mirrored, and there
// they keep their slots when inlined, so they are locals that the code names but leaves no code for (written
// and never read, or read once and folded), not unused ones; `color` fills the 4 bytes there, and may be the
// fade-ins' too in place of `step`.
// The fade-ins have at least 16 statements, since their callers call them: `step` and the named `iconX` (no slot)
// bring them there, where 15 let -inline auto expand them into DrawExhibitionCourseSelectFadeIn and
// DrawStuntModeCourseSelectFadeIn. `iconX` is a guess at the missing statement, after `ghostX = 53;` in
// DrawWeatherSelectorFadeIn; it matches anywhere in the function.
// Other named constants: only 80.0f, 30.0f, the color and 255 keep a slot when named; 64 and 246 keep none, and a
// named 70 or 178.0f changes the code.
// TODO: the fade-out functions convert t to an int twice before the test, in two stack slots; `step` keeps one
// conversion and the test makes the other. The redundant cast is odd, but it fixes that code in all five
// fade-out functions that slide the weather icons (DrawWeatherSelectorFadeOut and
// DrawChampionshipDayWeatherTableFadeOut too). `step = t; if (10 - step < 0)` gives the two conversions too, but
// t then keeps a slot, which DrawWeatherSelectorFadeOut doesn't have.
void DrawStuntModeCourseSelectWeatherFadeIn(void) {
    s32 step;
    s16 waves;
    s16 weather;
    s16 x;
    s32 iconX;
    PAD_STACK(0x1a);

    if (CharToCourseTransitionVal < 80.0f) {
        step = (s32)CharToCourseTransitionVal;
        x = WeatherIconSlideX[step - 70];
    } else {
        x = 0;
    }
    iconX = 83;
    GetStuntModeCourseEnv(GameKind.difficulty, &waves, &weather);
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + iconX, 178.0f);
    if (CharToCourseTransitionVal > 30.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

void DrawStuntModeCourseSelectWeatherFadeOut(void) {
    s16 waves;
    s16 weather;
    s16 x;
    f32 t;
    s32 step;
    PAD_STACK(0x1c);

    if (CharToCourseTransitionVal > 60.0f) {
        t = CharToCourseTransitionVal - 60.0f;
        step = (s32)t;
        if (10 - (s32)t < 0) {
            x = WeatherIconSlideX[0];
        } else {
            x = WeatherIconSlideX[10 - step];
        }
    } else {
        x = 0;
    }
    GetStuntModeCourseEnv(GameKind.difficulty, &waves, &weather);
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
    s32 step;
    s16 waves;
    s16 weather;
    s16 x;
    s32 iconX;
    PAD_STACK(0x1a);

    if (CharToCourseTransitionVal < 80.0f) {
        step = (s32)CharToCourseTransitionVal;
        x = WeatherIconSlideX[step - 70];
    } else {
        x = 0;
    }
    iconX = 83;
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + iconX, 178.0f);
    if (CharToCourseTransitionVal > 30.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

void DrawExhibitionCourseSelectWeatherFadeOut(void) {
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    s16 waves;
    s16 weather;
    s16 x;
    f32 t;
    s32 step;
    PAD_STACK(0x1a);

    if (CharToCourseTransitionVal > 60.0f) {
        t = CharToCourseTransitionVal - 60.0f;
        step = (s32)t;
        if (10 - (s32)t < 0) {
            x = WeatherIconSlideX[0];
        } else {
            x = WeatherIconSlideX[10 - step];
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
    s32 step;
    CourseSelectDifficultyState* state;
    s16 course;
    s16 weather;
    s16 x;
    s32 iconX;
    PAD_STACK(0x1a);

    if (CharToCourseTransitionVal < 80.0f) {
        step = (s32)CharToCourseTransitionVal;
        x = WeatherIconSlideX[step - 70];
    } else {
        x = 0;
    }
    iconX = 83;
    state = &CourseSelectStates[GameKind.difficulty];
    course = CourseMenuOrder[state->courseSelection];
    weather = CourseVariantFiles[course][20].weatherType;
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, x + iconX, 178.0f);
    if (CharToCourseTransitionVal > 30.0f) {
        MenuFadeAlpha = MenuFadeInOutVar;
        CurrentMenuSpritePtr->color1 = 0xBEF7FEFF;
        CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
        DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
        MenuFadeAlpha = 255;
    }
}

void DrawFreeRoamCourseSelectWeatherFadeOut(void) {
    CourseSelectDifficultyState* state;
    s16 weather;
    s16 x;
    f32 t;
    s32 step;
    PAD_STACK(0x20);

    if (CharToCourseTransitionVal > 60.0f) {
        t = CharToCourseTransitionVal - 60.0f;
        step = (s32)t;
        if (10 - (s32)t < 0) {
            x = WeatherIconSlideX[0];
        } else {
            x = WeatherIconSlideX[10 - step];
        }
    } else {
        x = 0;
    }
    state = &CourseSelectStates[GameKind.difficulty];
    weather = CourseVariantFiles[CourseMenuOrder[state->courseSelection]][20].weatherType;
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

    switch (CourseTitleAnim.state) {
    case 0:
        if (CourseTitleAnim.unk16 != state->courseSelection) {
            CourseTitleAnim.state = 1;
            CourseTitleAnim.speed = 0.2f;
        }
        break;
    case 1:
        CourseTitleAnim.progress += CourseTitleAnim.speed;
        CourseTitleAnim.progress = CourseTitleAnim.progress > 1.0f ? 1.0f : CourseTitleAnim.progress;
        if (1.0f == CourseTitleAnim.progress) {
            CourseTitleAnim.state = 3;
            CourseTitleAnim.unk16 = state->courseSelection;
        }
        CourseTitleAnim.value = (1.0f - CourseTitleAnim.progress) + 0.8f * CourseTitleAnim.progress;
        break;
    case 2:
        CourseTitleAnim.value = 0.75f;
        CourseTitleAnim.state = 3;
        break;
    case 3:
        CourseTitleAnim.progress -= CourseTitleAnim.speed;
        CourseTitleAnim.progress = CourseTitleAnim.progress < 0.0f ? 0.0f : CourseTitleAnim.progress;
        if (0.0f == CourseTitleAnim.progress) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
            CourseTitleAnim.state = 0;
            CourseTitleAnim.value = 1.0f;
        } else if (CourseTitleAnim.progress >= 0.25f) {
            t = 1.818f * (CourseTitleAnim.progress - 0.2f);
            CourseTitleAnim.value = 1.1f * (1.0f - t) + 0.85f * t;
        } else {
            t = 1.818f * (CourseTitleAnim.progress - 0.2f);
            CourseTitleAnim.value = (1.0f - t) + 1.1f * t;
        }
        break;
    }
    CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
    CurrentMenuSpritePtr->alpha = 255;
    if (CourseTitleAnim.state != 0) {
        CourseTitleAnim.value = CourseTitleAnim.value < 0.1f ? 0.1f : CourseTitleAnim.value;
        CurrentMenuSpritePtr->alpha = 255.0f * CourseTitleAnim.value;
        CurrentMenuSpritePtr->alpha = CurrentMenuSpritePtr->alpha > 255 ? 255 : CurrentMenuSpritePtr->alpha;
    }
    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
    CurrentMenuSpritePtr->alpha = 255;
}



// The championship course select: the day's weather table instead of the weather selector.
void DrawChampionshipMenuCourseSelect(void) {
    s32 r, g, b;
    PAD_STACK(8);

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

void DrawChampionshipMenuCourseSelectFadeIn(void) {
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
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    DrawChampionshipDayWeatherTableFadeIn();
    DrawChampionshipCourseIcons();
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        CourseTitleAnim.progress = 0.1f * (10.0f - t);
        CourseTitleAnim.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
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
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    DrawChampionshipDayWeatherTableFadeOut();
    DrawChampionshipCourseIcons();
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        CourseTitleAnim.progress = 0.1f * CharToCourseTransitionVal;
        CourseTitleAnim.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CourseTitleAnim.value = CourseTitleAnim.value < 0.1f ? 0.1f : CourseTitleAnim.value;
        CurrentMenuSpritePtr->alpha = 255.0f * CourseTitleAnim.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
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

void DrawTimeAttackCourseSelect(void) {
    s32 r, g, b;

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

void DrawTimeAttackCourseSelectFadeIn(void) {
    s32 t;
    s32 r, g, b;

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
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    DrawWeatherSelectorFadeIn();
    DrawCourseIcons();
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        CourseTitleAnim.progress = 0.1f * (10.0f - t);
        CourseTitleAnim.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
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
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    DrawWeatherSelectorFadeOut();
    DrawCourseIcons();
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        CourseTitleAnim.progress = 0.1f * CharToCourseTransitionVal;
        CourseTitleAnim.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CourseTitleAnim.value = CourseTitleAnim.value < 0.1f ? 0.1f : CourseTitleAnim.value;
        CurrentMenuSpritePtr->alpha = 255.0f * CourseTitleAnim.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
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

void DrawStuntModeCourseSelect(void) {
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
    DrawStuntModeCourseSelectWeather();
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    CurrentMenuSpritePtr->descriptor = 20;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
    CurrentMenuSpritePtr->alpha = 255;
    MenuFadeAlpha = 255;
}

void DrawStuntModeCourseSelectFadeIn(void) {
    s32 t;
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
    CurrentMenuSpritePtr->descriptor = 3;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = CourseSelectDifficultyTitleDescriptors[GameKind.difficulty];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    DrawStuntModeCourseSelectWeatherFadeIn();
    DrawCourseIcons();
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        CourseTitleAnim.progress = 0.1f * (10.0f - t);
        CourseTitleAnim.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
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
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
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
        CourseTitleAnim.progress = 0.1f * CharToCourseTransitionVal;
        CourseTitleAnim.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CourseTitleAnim.value = CourseTitleAnim.value < 0.1f ? 0.1f : CourseTitleAnim.value;
        CurrentMenuSpritePtr->alpha = 255.0f * CourseTitleAnim.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
}

// The weather and waves of the free roam course under the cursor (its variant 20).
// fabricated: like GetStuntModeCourseEnv.
static inline void GetFreeRoamCourseEnv(s16* waves, s16* weather) {
    CourseSelectDifficultyState* state = &CourseSelectStates[GameKind.difficulty];
    s16 course = CourseMenuOrder[state->courseSelection];
    *weather = CourseVariantFiles[course][20].weatherType;
    *waves = CourseVariantFiles[course][20].field4_0x3d;
}

// The weather icon and name of the free roam course under the cursor, while the course select is idle.
// fabricated: like DrawStuntModeCourseSelectWeather.
static void DrawFreeRoamCourseSelectWeather(void) {
    u32 color = 0xBEF7FEFF;
    s16 waves;
    s16 weather;
    PAD_STACK_INLINED(0x1a);

    GetFreeRoamCourseEnv(&waves, &weather);
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 83.0f, 178.0f);
    CurrentMenuSpritePtr->color1 = color;
    CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
    DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
}

void DrawFreeRoamCourseSelect(void) {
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
    DrawFreeRoamCourseSelectWeather();
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    CurrentMenuSpritePtr->descriptor = 20;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
    CurrentMenuSpritePtr->alpha = 255;
    MenuFadeAlpha = 255;
}

void DrawFreeRoamCourseSelectFadeIn(void) {
    s32 t;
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
    CurrentMenuSpritePtr->descriptor = 1;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        CourseTitleAnim.progress = 0.1f * (10.0f - t);
        CourseTitleAnim.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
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
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    DrawFreeRoamCourseSelectWeatherFadeOut();
    DrawCourseIcons();
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        CourseTitleAnim.progress = 0.1f * CharToCourseTransitionVal;
        CourseTitleAnim.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CourseTitleAnim.value = CourseTitleAnim.value < 0.1f ? 0.1f : CourseTitleAnim.value;
        CurrentMenuSpritePtr->alpha = 255.0f * CourseTitleAnim.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
        CurrentMenuSpritePtr->alpha = 255;
    }
}

void DrawMultiplayerStuntModeCourseSelect(void) {
    u8 alpha = MenuTransitionOpacityR.a;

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
    DrawStuntModeCourseSelectWeather();
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    CurrentMenuSpritePtr->descriptor = 20;
    CurrentMenuSpritePtr->color1 = 0xFFC800FF;
    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;
    DrawSpriteTinted(CurrentMenuSpritePtr, 241, 311);
    CurrentMenuSpritePtr->alpha = 255;
    MenuFadeAlpha = 255;
}

void DrawMultiplayerCourseSelect(void) {
    u8 alpha = MenuTransitionOpacityR.a;
    PAD_STACK(8);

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

// The weather icon and name of the exhibition race, while the course select is idle.
// fabricated: like DrawStuntModeCourseSelectWeather. Here the code reads waves and weather, so the frame pins
// their slots too: 4 bytes under waves (`color`) and the 0x1a bytes over weather.
static void DrawExhibitionCourseSelectWeather(void) {
    u32 color = 0xBEF7FEFF;
    s16 waves;
    s16 weather;
    PAD_STACK_INLINED(0x1a);

    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    CurrentMenuSpritePtr->descriptor = WeatherIconDescriptors[weather];
    DrawSpriteUntinted(CurrentMenuSpritePtr, 83.0f, 178.0f);
    CurrentMenuSpritePtr->color1 = color;
    CurrentMenuSpritePtr->descriptor = WeatherNameDescriptors[weather];
    DrawSpriteTinted(CurrentMenuSpritePtr, 64, 246);
}

void DrawExhibitionCourseSelect(void) {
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
    DrawExhibitionCourseSelectWeather();
    DrawCourseIcons();
    CourseSelectDrawCourseTitle();
    MenuFadeAlpha = 255;
}

void DrawExhibitionCourseSelectFadeIn(void) {
    s32 t;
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
    CurrentMenuSpritePtr->descriptor = 0;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);
    CurrentMenuSpritePtr->descriptor = 5;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 62.0f);
    if (CharToCourseTransitionVal >= 80.0f) {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, 216.0f, 88.0f);
    } else {
        CurrentMenuSpritePtr->descriptor = 65;
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    DrawExhibitionCourseSelectWeatherFadeIn();
    DrawCourseIcons();
    t = CharToCourseTransitionVal - 80.0f;
    if (CharToCourseTransitionVal > 80.0f) {
        CourseTitleAnim.progress = 0.1f * (10.0f - t);
        CourseTitleAnim.value = 0.2f + t / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CurrentMenuSpritePtr->alpha = 120;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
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
        DrawSpriteUntinted(CurrentMenuSpritePtr, CourseFrameSlideX[CourseFrameSlideIdx], 88.0f);
        CourseFrameSlideIdx += CourseFrameSlideStep;
        CourseFrameSlideIdx = CourseFrameSlideIdx < 0 ? 0 : CourseFrameSlideIdx;
        CourseFrameSlideIdx = CourseFrameSlideIdx > 19 ? 19 : CourseFrameSlideIdx;
    }
    DrawExhibitionCourseSelectWeatherFadeOut();
    DrawCourseIcons();
    if (CharToCourseTransitionVal < 10.0f) {
        if (1.0f == CharToCourseTransitionVal) {
            WaveBG_AddRippleRect(283, 290, 260, 60, 100);
        }
        CourseTitleAnim.progress = 0.1f * CharToCourseTransitionVal;
        CourseTitleAnim.value = (10.0f - CharToCourseTransitionVal) / 10.0f;
        CurrentMenuSpritePtr->descriptor = CourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
        CourseTitleAnim.value = CourseTitleAnim.value < 0.1f ? 0.1f : CourseTitleAnim.value;
        CurrentMenuSpritePtr->alpha = 255.0f * CourseTitleAnim.value;
        DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 283, 290, CourseTitleAnim.progress, CourseTitleAnim.value);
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
        if (GameKind.multiplayerStunt == 0) {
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

// The track of the character's theme, or the sound test's when its cheat is on.
// fabricated: its parameter and result temps are the 8 bytes at the bottom of InitCourseMenu's frame
static inline s32 CharacterMusicTrack(s32 character) {
    s32 track = character + 0x10;

    if (SoundTestCheatEnabled) {
        track = 0xF;
    }
    return track;
}

void InitCourseMenu(void) {
    GXColor black = { 0, 0, 0, 0xFF };
    s32 track;

    VersusStuntMode = 0;
    InCharacterCustomizeScreen = 0;
    CharCourseSlideTransition = 0;
    LoadSoundStateStack(3, -1);
    WaveBGInit();
    CourseMenuHeapFree = OSCheckHeap(MainHeap);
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
    GXInitTexObj(&FrameBufCopyTexObj, FrameBufCopy, 389, 279, GX_TF_RGB565, GX_CLAMP, GX_CLAMP, GX_FALSE);
    track = GetPlayingMusicFileIdx();
    if (track != 0x28 || GameKind.kind != 0) {
        if (GameKind.numPlayers > 1 || CurrentMenu == 0) {
            PlayMusicStream(MenuMusicTrackIdMaybe, -1, 0, 1);
        } else {
            track = CharacterMusicTrack(JetSkis[0].character);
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
    if (CourseMenuHeapFree - OSCheckHeap(MainHeap) != 0) {
        s32 free = OSCheckHeap(MainHeap);
        OSReport("**** Rory loves you -- (%d bytes)\n", CourseMenuHeapFree - free);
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

// The row of the 64-row forecast table for career points between min and min + range.
// fabricated: the same expression in three branches; its parameter and result temps are the 0x18 bytes that the
// original's frame has below its conversion slots.
static inline u8 ForecastIndex(u32 points, u32 min, f32 range) {
    return 64.0f * ((points - min) / range);
}

void PickChampionshipWeatherForecast(void) {
    s16 diff;
    u8(*forecasts)[8];
    u8 idx;

    diff = GameKind.difficulty;
    if (ChampionshipCareerPoints[diff] < 300) {
        forecasts = ChampionshipForecastsLow;
        idx = ForecastIndex(ChampionshipCareerPoints[diff], 0, 300.0f);
    } else if (ChampionshipCareerPoints[diff] < 1000) {
        forecasts = ChampionshipForecastsMid;
        idx = ForecastIndex(ChampionshipCareerPoints[diff], 300, 700.0f);
    } else if (ChampionshipCareerPoints[diff] < 7000) {
        forecasts = ChampionshipForecastsHigh;
        if (ChampionshipCareerPoints[diff] >= 7000) {
            ChampionshipCareerPoints[diff] = 6999;
        }
        idx = ForecastIndex(ChampionshipCareerPoints[diff], 1000, 6000.0f);
    } else {
        forecasts = ChampionshipForecastsRandom;
        idx = rand() % 10;
    }
    WeatherForecast = forecasts[idx];
    // The original keeps diff and the unit's .data base in saved registers across rand() with no use after it,
    // which only a dead use after the pick gives (the compiler computes liveness before it deletes dead
    // instructions). Any read of an object in this .data indexed by diff matches, so which one is a guess.
    DEBUG_PRINT("weather %s\n", WeatherDebugNames[diff]);
}

// For each course and race, picks one of the course's weather variants whose weather is the forecast's.
// TODO: the weather local and its DEBUG_PRINT after the i loop are a guess: the original saves r16-r31 with r17
// and r26 never used, two dead values live across the memset, which a dead read keeps (the compiler computes
// liveness before it deletes dead instructions). A local declared between course and n, read only by an array
// index in a print, gives r17; the print's hoisted WeatherDebugNames base gives r26 only when the print is
// generated between the i loop and the pick. Comparing weather in the loop instead of WeatherForecast[race], or
// no print, doesn't match.
void PickWeatherVariantPerCourse(void) {
    s16 race;
    s16 first;
    s16 count;
    s16 course;
    u8 weather;
    s16 pick;
    u8 n;
    s16 variant;
    u8 candidates[8];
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
    memset(CourseVariantPerRace, 0, sizeof(CourseVariantPerRace));
    for (course = 0; course < 10; course++) {
        for (race = 0; race < count; race++) {
            weather = WeatherForecast[race];
            n = 0;
            memset(candidates, 0, sizeof(candidates));
            for (i = first; i < first + count; i++) {
                if (WeatherForecast[race] == CourseVariantFiles[course][i].weatherType) {
                    candidates[n] = i;
                    n++;
                }
            }
            DEBUG_PRINT("weather %s\n", WeatherDebugNames[weather]);
            if (n == 0 || n > count) {
                variant = first;
            } else {
                if (GameKind.kind == 1 || PasswordScreenActive != 0) {
                    pick = 0;
                } else {
                    pick = rand() % n;
                }
                variant = candidates[pick];
            }
            CourseVariantPerRace[course][race] = variant;
        }
    }
    for (course = 0; course < 10; course++) {
        for (race = 0; race < count; race++) {
            DEBUG_PRINT("%d ", CourseVariantPerRace[course][race]);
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
        ChampionshipRaceTimes[i] = 0;
    }
    FirstChampionshipRace = 1;
    WeatherOrRaceIndex = 0;
    ChampionshipWon = 0;
    for (i = 0; i < 10; i++) {
        CourseSelectStates[GameKind.difficulty].champCourseRaced[i] = 0;
        ChampionshipCourseRank[i] = -1;
        ChampionshipRaceCourse[i] = -1;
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
    MusicVolOnEntry = MusicVolSetting;
    SfxVolOnEntry = SfxVolSetting;
    VoiceVolOnEntry = VoiceVolSetting;
    SoundModeOnEntry = SoundMode;
    if (NextMenuSpritePtr != NULL) {
        CurrentMenuSpritePtr = NextMenuSpritePtr;
        NextMenuSpritePtr = NULL;
    } else {
        SavedGameStateTimer = GameStateTimer;
    }
    BackMenu = 0;
    RecordsTabSelectionMaybe = 0;
    AudioSettTrackSelection = 0;
    AudioSettingsSaveConfirmed = 0;
    for (i = 0; i < 4; i++) {
        AudioSettingsSpeakerPulse[i] = rand() / (f32)RAND_MAX;
    }
    SoundModeToRestore = SoundMode;
    FadeOutMusic(15);
    LoadSoundStateStack(5, 0);
    StreamAlloc(127);
    AudioVisualizerInit(392, 64);
    AudioSettingsStreamStarted = 0;
    AudioSettingsSoundModeVoice = -1;
    AudioSettingsSfxVolVoice = -1;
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
    if (AudioSettingsSoundModeVoice != -1 || SndFXCheck(AudioSettingsSoundModeVoice) != -1) {
        SndFXKeyOff(AudioSettingsSoundModeVoice);
        AudioSettingsSoundModeVoice = -1;
    }
    if (AudioSettingsSfxVolVoice != -1 || SndFXCheck(AudioSettingsSfxVolVoice) != -1) {
        SndFXKeyOff(AudioSettingsSfxVolVoice);
        AudioSettingsSfxVolVoice = -1;
    }
    StopSoundQueueHeadEntry();
    OSCheckHeap(MainHeap);
}

/// TODO: frame-only: PAD_STACK stands in for 8 unexplained frame bytes (an unused `u8 volume` fits too).
// The audio settings screen: the music test track, the music, sound effect and voice volumes, the sound mode and
// the default settings. The selected track plays while the screen is open; B asks to save changed settings.
void AudioSettingsUpdate(void) {
    PAD_STACK(8);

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
    if (AudioSettingsStreamStarted == 0) {
        AudioSettingsStreamStarted = 1;
        StreamOpen(GetMusicTrackFilePath(AudioSettTrackSelection), 0, 0, 0x70,
                   MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127, 48000);
        StreamActivate();
    }
    if (MenuTransitionState == 2) {
        if (AudioSettingsSaveConfirmed == 0) {
            SaveConfirmPopupUpdate();
            if (SaveConfirmPopupAnswer[0] == 0 || SaveConfirmPopupAnswer[0] == 1) {
                if (SaveConfirmPopupAnswer[0] == 1) {
                    AudioSettingsSaveConfirmed = 1;
                    setCardData(&MusicVolSetting, 0x26, 4);
                    setCardData(&SfxVolSetting, 0x2A, 4);
                    setCardData(&VoiceVolSetting, 0x2E, 4);
                    setCardData(&SoundMode, 0x32, 4);
                    UpdateMemCardSaveStateMachine();
                } else {
                    getCardData(&MusicVolSetting, 0x26, 4);
                    getCardData(&SfxVolSetting, 0x2A, 4);
                    getCardData(&VoiceVolSetting, 0x2E, 4);
                    SetSoundOutputMode(SoundModeToRestore + 127);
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
                SfxVolSetting = MusicVolSetting = VoiceVolSetting = 127;
                SetStreamVolume(MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127);
                SetSoundOutputMode(128);
                PlaySfx(24, 127, 64);
            }
        } else if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            PlaySfx(23, 127, 64);
            MenuExitDelay = 1;
            MenuTransitionState = 2;
            if ((MusicVolOnEntry != MusicVolSetting || SfxVolOnEntry != SfxVolSetting || VoiceVolOnEntry != VoiceVolSetting ||
                 SoundModeOnEntry != SoundMode) &&
                IsCardSavingEnabled() == 1) {
                SaveConfirmPopupInit_800d97e8(0);
                AudioSettingsSaveConfirmed = 0;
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
                    StreamOpen(GetMusicTrackFilePath(AudioSettTrackSelection), 0, 0, 0x70,
                               MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127, 48000);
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
                        if (AudioSettingsSfxVolVoice != -1 || SndFXCheck(AudioSettingsSfxVolVoice) != -1) {
                            SndFXKeyOff(AudioSettingsSfxVolVoice);
                            AudioSettingsSfxVolVoice = -1;
                        }
                        AudioSettingsSfxVolVoice = PlaySfx(175, 127, 64);
                    }
                    break;
                case 4:
                    if (SoundMode > 0) {
                        if (AudioSettingsSoundModeVoice != -1 || SndFXCheck(AudioSettingsSoundModeVoice) != -1) {
                            SndFXKeyOff(AudioSettingsSoundModeVoice);
                            AudioSettingsSoundModeVoice = -1;
                        }
                        SetSoundOutputMode(SoundMode - 1 + 127);
                        SndWriteFlag(0, SoundMode);
                        AudioSettingsSoundModeVoice = PlaySfx(197, 127, 255);
                    } else {
                        if (AudioSettingsSoundModeVoice != -1 || SndFXCheck(AudioSettingsSoundModeVoice) != -1) {
                            SndFXKeyOff(AudioSettingsSoundModeVoice);
                            AudioSettingsSoundModeVoice = -1;
                        }
                        SetSoundOutputMode(129);
                        SndWriteFlag(0, SoundMode);
                        AudioSettingsSoundModeVoice = PlaySfx(197, 127, 255);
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
                    StreamOpen(GetMusicTrackFilePath(AudioSettTrackSelection), 0, 0, 0x70,
                               MusicVolSetting * MusicFileDefaultVolumes[GetMusicTrackFileIdx(AudioSettTrackSelection)] / 127, 48000);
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
                        if (AudioSettingsSfxVolVoice != -1 || SndFXCheck(AudioSettingsSfxVolVoice) != -1) {
                            SndFXKeyOff(AudioSettingsSfxVolVoice);
                            AudioSettingsSfxVolVoice = -1;
                        }
                        AudioSettingsSfxVolVoice = PlaySfx(175, 127, 64);
                    }
                    break;
                case 4:
                    if (SoundMode < 2) {
                        if (AudioSettingsSoundModeVoice != -1 || SndFXCheck(AudioSettingsSoundModeVoice) != -1) {
                            SndFXKeyOff(AudioSettingsSoundModeVoice);
                            AudioSettingsSoundModeVoice = -1;
                        }
                        SetSoundOutputMode(SoundMode + 1 + 127);
                        SndWriteFlag(0, SoundMode);
                        AudioSettingsSoundModeVoice = PlaySfx(197, 127, 255);
                    } else {
                        if (AudioSettingsSoundModeVoice != -1 || SndFXCheck(AudioSettingsSoundModeVoice) != -1) {
                            SndFXKeyOff(AudioSettingsSoundModeVoice);
                            AudioSettingsSoundModeVoice = -1;
                        }
                        SetSoundOutputMode(127);
                        SndWriteFlag(0, SoundMode);
                        AudioSettingsSoundModeVoice = PlaySfx(197, 127, 255);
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
    u8 _[0x18]; // TODO: unexplained frame space, like PAD_STACK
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
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 279.0f, 85.0f, 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[2]),
                                 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[2]));
        if (shake[2] != 0) {
            ShakeWaveBGWater(320, 119, 34, 120);
        }
        break;
    case 1:
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 69.0f, 143.0f, 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[0]),
                                 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[0]));
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 491.0f, 143.0f, 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[1]),
                                 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[1]));
        if (shake[0] != 0) {
            ShakeWaveBGWater(109, 183, 40, 120);
        }
        if (shake[1] != 0) {
            ShakeWaveBGWater(531, 183, 40, 120);
        }
        break;
    case 2:
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 279.0f, 85.0f, 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[2]),
                                 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[2]));
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 69.0f, 143.0f, 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[0]),
                                 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[0]));
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 491.0f, 143.0f, 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[1]),
                                 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[1]));
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 30.0f, 350.0f, 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[3]),
                                 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[3]));
        DrawSpriteScaledCentered(CurrentMenuSpritePtr, 530.0f, 350.0f, 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[3]),
                                 0.9 + 0.1f * (1.0f - AudioSettingsSpeakerPulse[3]));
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

void AudioSettingsDraw(void) {
    u8 _[4]; // TODO: like PAD_STACK, but above color (declared first, highest stack address)
    GXColor color = { 255, 255, 255, 0 };
    s32 i;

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
    if (AudioSettingsSaveConfirmed == 0) {
        SaveConfirmPopupDraw(0);
    } else if (MemCardScreenActive != 0) {
        DrawSaveMenuScreen();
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

// TODO: 13 lines, 4 with registers masked: the scheduling of the setup before the loop and of the course lookup.
// The DEBUG_PRINT of CourseInDifficulty[course] and start read before the state pointer give 25 -> 12 masked (8 -> 4
// with registers masked; the print alone 21 and 8, start alone 21 and 4); CourseSelectCycleCourse has an OSReport.
// Left: ours issues the courseSelection address (state + 0x13C) before the CourseMenuOrder base, which the
// original issues right after start's lha (a scheduler tie broken by the order the loop's hoisted code is
// generated in: mwcc_sched can't tell from statement orders), and the lbzx of CourseInMode[course] before the add of
// &CourseInDifficulty[course] (its critical path: lbzx's latest start is 6, the add's 8); the original has course in
// r0, ours r7. print_probe on top of the print finds no second read; no declaration order helps; course s8/u8 gives
// 9 masked but adds an extsb (wrong code).
// Earlier notes: int locals for the two flags give the original's loads and extsb order (s8 locals delay the second
// extsb, s32 is worse). mwcc_whatif (before the print): the original keeps the copy of `start` made for the ==
// compare; a named copy of the selection for the compare keeps it (not kept: invents a local). Code motion hoists
// the compare's `extsh` of start out of the loop and constant propagation removes it (unique_definitions in
// ConstantPropagation.c); the original's copy could be that extsh left by a second definition of start.
// 2026-12-06: with no state local the address is hoisted too, but still issued before the CourseMenuOrder base
// (19 masked); state after tries = 0 changes nothing; state set in the loop or start read through state is worse.
// The original also issues tries = 0 (an li, which ranks after an addi) before the state addi, so its state addi
// was not ready yet or not an addi before colouring; and the original reuses the row register for state.
// mwcc_whatif (2026-12-08): the first pass's tie is state's addi, generated before the loop, against the hoisted
// CourseMenuOrder addi; code motion hoists the then-blocks' invariants first and then the main path in order
// (docs/matching/scheduling.md), so a state address hoisted from the loop's first block still comes first.
// The ledger has the types, loop shapes and orders tried.
s32 RecordsCycleCourse(s16 dir) {
    CourseSelectDifficultyState* state;
    s16 start;
    s16 course;
    s32 tries;
    int inMode;
    int inDifficulty;

    start = CourseSelectStates[RecordsDifficulty].courseSelection;
    state = &CourseSelectStates[RecordsDifficulty];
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
        DEBUG_PRINT("skipped course, in difficulty: %d\n", CourseInDifficulty[course]);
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
    MenuShakeWaterPending = 0;
    state = &CourseSelectStates[RecordsDifficulty];
    RecordsSetupCourseListMaybe();
    LoadGameDataFromSaveSlot();
    MenuItemsHighlightInit(CourseIconAnims, 10, state->courseSelection);
    MenuItemsHighlightInit(&CourseTitleAnim, 1, state->courseSelection);
    CourseTitleAnim.unk16 = state->courseSelection;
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
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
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
            MenuShakeWaterPending = 1;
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
                MenuShakeWaterPending = 1;
            } else {
                RecordsDifficulty = RecordsTabSelectionMaybe - 3;
                CourseSelectStates[RecordsDifficulty].courseSelection = 0;
                RecordsSetupCourseListMaybe();
                MenuShakeWaterPending = 1;
            }
            state = &CourseSelectStates[RecordsDifficulty];
            CourseIconAnims[state->courseSelection].state = 2;
            CourseIconAnims[state->courseSelection].value = 0.75f;
            MenuItemsHighlightInit(&CourseTitleAnim, 1, state->courseSelection);
            CourseTitleAnim.unk16 = state->courseSelection;
        }
        if (ButtonDownBitfield[0] & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            MenuShakeWaterPending = 1;
            SavedGameStateTimer = GameStateTimer;
            if (ButtonDownBitfield[0] & PAD_BUTTON_LEFT) {
                if (RecordsCycleCourse(-1) != 0) {
                    MenuShakeWaterPending = 1;
                    PlaySfx(0x1A, 0x7F, 0x40);
                }
            } else if (ButtonDownBitfield[0] & PAD_BUTTON_RIGHT) {
                if (RecordsCycleCourse(1) != 0) {
                    MenuShakeWaterPending = 1;
                    PlaySfx(0x1A, 0x7F, 0x40);
                }
            }
        }
        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, -1);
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
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, 0.0f, CourseIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = 21;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, 0.0f, CourseIconAnims[i].value);
                CurrentMenuSpritePtr->alpha = 120;
            } else if (CourseIconAnims[i].state != 0) {
                CurrentMenuSpritePtr->descriptor = 16;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = RecordsCourseIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
            }
            n++;
        }
    }
    CurrentMenuSpritePtr->alpha = 255;
    for (i = n = 0; i < 10 && n < NumUnlockedCoursesMaybe; i++) {
        if (CourseInMode[CourseMenuOrder[i]] != 0) {
            if (CourseIconAnims[i].state == 0) {
                CurrentMenuSpritePtr->descriptor = 16;
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                CurrentMenuSpritePtr->color1 = 0xFFFFFFFF;
                CurrentMenuSpritePtr->descriptor = RecordsCourseIconDescriptors[i];
                DrawSpriteScaledOnWater(CurrentMenuSpritePtr, RecordsCourseIconX[n], 145, CourseIconAnims[i].progress,
                                        CourseIconAnims[i].value);
                if (CourseIconAnims[i].shakeWaterPending != 0 || MenuShakeWaterPending != 0) {
                    ShakeWaveBGWater(RecordsCourseIconX[n] + 25, 180, 25, 120);
                    CourseIconAnims[i].shakeWaterPending = 0;
                    MenuShakeWaterPending = 0;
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
    switch (CourseTitleAnim.state) {
    case 0:
        if (CourseTitleAnim.unk16 != state->courseSelection) {
            CourseTitleAnim.state = 1;
            CourseTitleAnim.speed = 0.2f;
        }
        break;
    case 1:
        CourseTitleAnim.progress += CourseTitleAnim.speed;
        CourseTitleAnim.progress = CourseTitleAnim.progress > 1.0f ? 1.0f : CourseTitleAnim.progress;
        if (1.0f == CourseTitleAnim.progress) {
            CourseTitleAnim.state = 3;
            CourseTitleAnim.unk16 = state->courseSelection;
        }
        CourseTitleAnim.value = (1.0f - CourseTitleAnim.progress) + 0.8f * CourseTitleAnim.progress;
        break;
    case 2:
        CourseTitleAnim.value = 0.75f;
        CourseTitleAnim.state = 3;
        break;
    case 3:
        CourseTitleAnim.progress -= CourseTitleAnim.speed;
        CourseTitleAnim.progress = CourseTitleAnim.progress < 0.0f ? 0.0f : CourseTitleAnim.progress;
        if (0.0f == CourseTitleAnim.progress) {
            WaveBG_AddRippleRect(259, 104, 230, 40, 100);
            CourseTitleAnim.state = 0;
            CourseTitleAnim.value = 1.0f;
        } else if (CourseTitleAnim.progress >= 0.25f) {
            t = 1.818f * (CourseTitleAnim.progress - 0.2f);
            CourseTitleAnim.value = 1.1f * (1.0f - t) + 0.85f * t;
        } else {
            t = 1.818f * (CourseTitleAnim.progress - 0.2f);
            CourseTitleAnim.value = (1.0f - t) + 1.1f * t;
        }
        break;
    }
    CurrentMenuSpritePtr->descriptor = RecordsCourseTitleSpriteDescriptors[CourseTitleAnim.unk16];
    if (CourseTitleAnim.state != 0) {
        CurrentMenuSpritePtr->alpha = 255.0f - 255.0f * CourseTitleAnim.progress;
    }
    DrawSpriteScaledOnWater(CurrentMenuSpritePtr, 259, 84, CourseTitleAnim.progress, CourseTitleAnim.value);
    CurrentMenuSpritePtr->alpha = 255;
}

// fabricated: the records screens' frames have room for its record pointer and its named result in each call.
// The weather type of a record of the course selected in the records menu.
static inline s16 RecordsWeatherType(TimeRecord* record) {
    s16 type = CourseVariantFiles[CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection]]
                                 [(s16)record->weather]
                                     .weatherType;
    return type;
}

// The three best times of the selected course and difficulty, then the best lap: character, initials, time, place and weather.
// The hard best lap tests the first course's record for "no record" (BestLapRecordsHard[0]) and draws sprite 29 under the character, as in the original.
void RecordsDrawTimeAttack(void) {
    CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];
    char str[64]; // unused, needed for the stack frame size (RecordsDrawStuntScores has the same buffer)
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
                weather = RecordsWeatherType(&BestTimeRecordsNormal[CourseMenuOrder[state->courseSelection]][i]);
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
                weather = RecordsWeatherType(&BestTimeRecordsHard[CourseMenuOrder[state->courseSelection]][i]);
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
                weather = RecordsWeatherType(&BestTimeRecordsExpert[CourseMenuOrder[state->courseSelection]][i]);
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
            weather = RecordsWeatherType(&BestLapRecordsNormal[CourseMenuOrder[state->courseSelection]]);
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
            weather = RecordsWeatherType(&BestLapRecordsHard[CourseMenuOrder[state->courseSelection]]);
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
            weather = RecordsWeatherType(&BestLapRecordsExpert[CourseMenuOrder[state->courseSelection]]);
        }
        break;
    }
    if (hasRecord) {
        CurrentMenuSpritePtr->descriptor = RecordsWeatherDescriptors[weather];
        DrawSpriteUntinted(CurrentMenuSpritePtr, 548.0f, RecordsRowTextY[i]);
    }
}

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
                weather = RecordsWeatherType(&StuntRecordsNormal[CourseMenuOrder[state->courseSelection]][i]);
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
                weather = RecordsWeatherType(&StuntRecordsHard[CourseMenuOrder[state->courseSelection]][i]);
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
                weather = RecordsWeatherType(&StuntRecordsExpert[CourseMenuOrder[state->courseSelection]][i]);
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
        MenuExitDelay--;
        if (MenuExitDelay == 0) {
            MenuTransitionState = 5;
        }
    } else if (MenuTransitionState == 5) {
        NextMenu = BackMenu;
    } else {
        MenuArrowBlinkUpdate();
        if (ButtonDownBitfield[0] & PAD_BUTTON_A) {
            PlaySfx(0x18, 0x7F, 0x40);
            MenuExitDelay = 1;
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
    RumbleSaveConfirmed = 0;
    RumbleEnabledOnEntry = RumbleEnabledMaybe;
    TEXGetGXTexObjFromPalette(CurrentMenuSpritePtr->texPalette, &RumbleRippleTexObj, 1);
    WaveLinearizeTexData(&RumbleRippleTexObj);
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
        if (RumbleSaveConfirmed == 0) {
            SaveConfirmPopupUpdate();
            if (SaveConfirmPopupAnswer[0] == 0 || SaveConfirmPopupAnswer[0] == 1) {
                if (SaveConfirmPopupAnswer[0] == 1) {
                    RumbleSaveConfirmed = 1;
                    setCardData(&RumbleEnabledMaybe, 0x3332, 4);
                    UpdateMemCardSaveStateMachine();
                } else {
                    RumbleEnabledMaybe = RumbleEnabledOnEntry;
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
            if (RumbleEnabledOnEntry != RumbleEnabledMaybe && IsCardSavingEnabled() == 1) {
                SaveConfirmPopupInit_800d97e8(0);
                RumbleSaveConfirmed = 0;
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
            MenuShakeWaterPending = 1;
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
        if (RumbleDemoPulseTimer < 32) {
            shake = RumbleMenuFloat * sinf(70.0f * GameStateTimer);
        } else {
            shake = 0;
        }
        CurrentMenuSpritePtr->descriptor = 2;
        DrawSpriteUntinted(CurrentMenuSpritePtr, shake + 77, 148.0f);
        if (shake != 0 && RumbleDemoPulseTimer < 32) {
            AddRumble(0, 256, 32);
            if (!(GameStateFrameCounter & 7)) {
                WaveBG_AddRippleFromTexture(shake * 5 + 77, 148, 246, 185, 100, &RumbleRippleTexObj);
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
        RumbleDemoPulseTimer = (RumbleDemoPulseTimer + 1) & 63;
        if (RumbleDemoPulseTimer == 63) {
            RecordsTabSelectionMaybe++;
            if (RecordsTabSelectionMaybe > 5) {
                StopAllRumble();
                RecordsTabSelectionMaybe = 0;
            }
        }
    } else {
        RumbleDemoPulseTimer = 0;
    }
    if (RumbleSaveConfirmed == 0) {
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
        GameKind.numCharacters = PasswordGameKindBits == 0x40 ? 8 : 1;
        GameKind.maxBuoyMisses = 5;
        GameKind.numLaps = 3;
        GameKind.multiplayerStunt = 0;
        GameKind.kind = PasswordGameKindBits == 0x40 ? 0 : PasswordGameKindBits == 0x80 ? 1 : PasswordGameKindBits == 0xC0 ? 2 : 4;
        GameKind.difficulty = PasswordDifficultyBits == 0x10 ? 0 : PasswordDifficultyBits == 0x20 ? 1 : 2;
        GameKind.course = PasswordGameKindBits == 0x40 ? 0 : PasswordCourse;
        if (GameKind.kind == 1) {
            GameKind.weather = GetWeatherIndexForDifficulty(GameKind.difficulty, PasswordWeather);
        } else if (GameKind.kind == 2) {
            GameKind.weather = StuntCourseVariants[GameKind.course][GameKind.difficulty];
        } else if (GameKind.kind == 4) {
            GameKind.weather = 20;
        } else {
            ResetChampionshipProgress();
            forecasts = PasswordWeather < 64    ? ChampionshipForecastsLow
                        : PasswordWeather < 128 ? ChampionshipForecastsMid
                                             : ChampionshipForecastsHigh;
            WeatherForecast = forecasts[PasswordWeather % 64];
            PickWeatherVariantPerCourse();
        }
    }
}

void PasswordMenuUpdate(void) {
    PasswordEntryUpdate();
    if (PasswordScreenActive == 0) {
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
    InitSpriteFromTexPalette(&MaskSprite, pal, "mask.tpl");
    TEXGetGXTexObjFromPalette(MaskSprite->texPalette, &MaskTexObj, 0);
}
