#ifndef WR_WRSTATUS_H
#define WR_WRSTATUS_H

// Functions of wrStatus.c.

#include <dolphin.h>

typedef struct FileContents FileContents;

void LoadHudSprites(void);
void LoadStartSignalFile(void);
void InitStartSignal(void);
void FreeStartSignal(void);
void InitMultiPlayerBorder(FileContents* file);
void FreeMultiPlayerBorder(void);
void InitRaceHudState(void);
void DrawRaceHUD(s32 window);
void UpdateStuntScoreNotifications(s16 player);
void DrawStuntScoreNotifications(s16 player, s16 x, s16 y);
void DrawMultiplayerHUDs(void);
void AddStuntScoreNotification(s16 player, s32 kind, s32 points, s32 raised);
void UpdateStartCountdown(void);
void UpdateCourseOutCountdown(void);
void UpdateWrongWayArrow(void);
void InitArrow(FileContents* file);
void InitRaceTutorialHudState(void);

#endif // WR_WRSTATUS_H
