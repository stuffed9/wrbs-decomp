#ifndef WR_WRRESET_H
#define WR_WRRESET_H

// Functions of wrReset.c.

#include <dolphin.h>

void CheckResetRequest(s32 unused);
BOOL CheckQuitRaceButtonCombo(void);
void QuitRaceToMenu(void);

extern s16 SmthDvdCheckDiskFailed;

#endif // WR_WRRESET_H
