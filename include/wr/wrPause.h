#ifndef WR_WRPAUSE_H
#define WR_WRPAUSE_H

// Functions of wrPause.c.

#include <dolphin.h>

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

#endif // WR_WRPAUSE_H
