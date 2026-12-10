#ifndef WR_WROPENING_H
#define WR_WROPENING_H

// Functions of wrOpening.c.

#include <dolphin.h>
#include <wr/sprite.h>

void OpeningStateInit(void);
void OpeningStateUpdate(void);
void DrawOpeningPanelBackground(void);
void DrawOpeningChampionship(void);
void DrawOpeningRecordTime(s32 y, s32 time);
void DrawOpeningTimeAttack(void);
void DrawOpeningStuntScore(s32 score);
void DrawOpeningStuntMode(void);
void OpeningStateDraw(void);
void OpeningStateEnd(void);

extern u32 OpeningStartSfx;
extern Sprite* OpeningSprite;

#endif // WR_WROPENING_H
