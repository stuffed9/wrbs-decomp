#ifndef WR_WRREWARD_H
#define WR_WRREWARD_H

// Functions of wrReward.c.

#include <dolphin.h>

void RewardStateInit(void);
void RewardStateEnd(void);
void RewardStateUpdate(void);
void RewardStateDraw(void);
void RewardOverlayInit(void);
void RewardOverlayDraw(void);

extern u8 NewBestChampRank;

#endif // WR_WRREWARD_H
