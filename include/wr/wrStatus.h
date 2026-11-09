#ifndef WR_WRSTATUS_H
#define WR_WRSTATUS_H

// Functions of wrStatus.c.

#include <dolphin.h>

typedef struct FileContents FileContents;

// Not decompiled yet: these signatures come from their callers.
void LoadHudSprites(void);
void LoadStartSignalFile(void);
void InitStartSignal(void);
void FreeStartSignal(void);
void InitMultiPlayerBorder(FileContents* file);
void FreeMultiPlayerBorder(void);
void InitRaceHudState(void);
void DrawRaceHUD(s16 window);
void UpdateStuntScoreNotifications(s16 player);
void DrawMultiplayerHUDs(void);

#endif // WR_WRSTATUS_H
