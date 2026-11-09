#ifndef WR_SOUNDSTACK_H
#define WR_SOUNDSTACK_H

// Functions of soundstack.c.

#include <dolphin.h>

void LoadSoundBanksToAram(void);
void LoadSoundStateStack(u32 state, s32 arg);
void SetWeatherSoundParams(u8* params);

#endif // WR_SOUNDSTACK_H
