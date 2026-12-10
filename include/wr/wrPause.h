#ifndef WR_WRPAUSE_H
#define WR_WRPAUSE_H

// Functions of wrPause.c.

#include <dolphin.h>
#include <wr/sprite.h>

void EnterPauseMenu(void);
void UpdatePauseMenu(void);
void UpdateChampionshipExitConfirmation(void);
void UpdateChampionshipRetireConfirmation(void);
void DrawPauseMenuDarkFilter(void);
void DrawChampionshipPauseMenuList(void);
void DrawStuntModePauseMenuList(void);
void DrawTimeAttackPauseMenuList(void);
void DrawMultiplayerPauseMenuList(void);
void DrawFreeRoamPauseMenuList(void);
void DrawPauseMenuOptions(void);
void DrawTutorialPauseMenuList(void);
void DrawChampionshipExitConfirmationList(void);
void DrawChampionshipRetireConfirmationList(void);
s32 UpdatePauseMenuAndInputsMaybe(void);
void DrawPauseMenu(void);

extern s32 RetiredFromPause; // set on retiring
extern s32 TutorialPauseDisabled; // set when a lesson succeeds
extern Sprite* PauseSpritePtr;

#endif // WR_WRPAUSE_H
