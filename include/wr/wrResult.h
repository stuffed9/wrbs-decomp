#ifndef WR_WRRESULT_H
#define WR_WRRESULT_H

// Functions of wrResult.c.

#include <dolphin.h>

void ResultStateInit(void);
void ResultStateEnd(void);
void ResultStateUpdate(void);
void ResultStateDraw(void);

extern s32 CurChampionshipPlaceByRacer[8];
extern char PlayerInitials[4];

#endif // WR_WRRESULT_H
