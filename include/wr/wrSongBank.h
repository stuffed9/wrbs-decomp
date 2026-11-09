#ifndef WR_WRSONGBANK_H
#define WR_WRSONGBANK_H

// Functions of wrSongBank.c.

#include <dolphin.h>

void AllocUnusedSoundBuffers(void);
void LoadSongBank(char* name);
void MuteMasterVolume(void);
void RestoreMasterVolume(void);
void StopSongSeqs(void);
BOOL IsSongSeqActiveMaybe(void);
void FreeSongBank(void);

#endif // WR_WRSONGBANK_H
