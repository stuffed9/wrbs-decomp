#ifndef WR_WRRAINDROPLETS_H
#define WR_WRRAINDROPLETS_H

// Functions of wrRainDroplets.c.

#include <dolphin.h>

void InitRainDroplets(void);
void FreeRainDroplets(void);
void ClearRainDroplets(void);
s8 SpawnRainDroplet(s16 x, s16 y, s16 lifetime);
void UpdateRainDroplets(void);
void DrawRainDropletDistortion(void);
void PlayRetireSplashEffect(s16 player, f32 strength);

#endif // WR_WRRAINDROPLETS_H
