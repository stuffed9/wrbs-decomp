#ifndef WR_SOUNDSTACK_H
#define WR_SOUNDSTACK_H

// Functions of soundstack.c.

#include <dolphin.h>

// The header of introvoicesEng.dat: where each voice line is, in sound/snddata.obj once loaded
typedef struct SndDataEntry {
    u32 offset;
    u32 length;
} SndDataEntry;

typedef struct SndDataTable {
    s32 count; // compared signed (cmpw) by LoadSoundBanksToAram
    SndDataEntry entries[1];
} SndDataTable;

extern SndDataTable* lbl_806912C0;
extern const u8 PitCrewFileLetters[9];

void LoadSoundBanksToAram(void);
void LoadSoundStateStack(u32 state, s32 arg);
void SetWeatherSoundParams(u8* params);

#endif // WR_SOUNDSTACK_H
