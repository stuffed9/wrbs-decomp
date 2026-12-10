#ifndef WR_WRHUDMAP_H
#define WR_WRHUDMAP_H

// Functions of wrhudmap.c.

#include <dolphin.h>

void DrawMiniMap(void);
void LoadHudMapTex(void);
void InitHudMap(void);
void FreeHudMap(void);
void InitMiniMapArrowTexture(void);

extern s32 HudMapFallY;

#endif // WR_WRHUDMAP_H
