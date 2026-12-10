#ifndef WR_WRSNDARCHIVE_H
#define WR_WRSNDARCHIVE_H

// Functions of wrSndArchive.c.

#include <dolphin.h>

void SndDVDReadCallback(s32 result, DVDFileInfo* fileInfo);
void SndDVDReadSync(DVDFileInfo* fileInfo, void* addr, s32 length, s32 offset);
void OpenSndDataArchive(char* path);
void CloseSndDataArchive(void);
s32 FindSndFileOffset(char* name, u32* size);
void* LoadSndFile(char* name, u32* outSize, s32 useCurrHeap);
void* LoadSndFileAsync(char* name, u32* outSize, s32 useCurrHeap, DVDCallback callback, s32 prio);

extern DVDFileInfo SoundEffectsDVDFileInfo;
extern u8 SoundTestCheatEnabled;
extern u8 SoundTestCheatCharacter;

#endif // WR_WRSNDARCHIVE_H
