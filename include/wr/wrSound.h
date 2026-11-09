#ifndef WR_WRSOUND_H
#define WR_WRSOUND_H

// Functions of wrSound.c.

#include <dolphin.h>

void* AXFXAllocFunction(u32 size);
void fn_80036AC8(void* addr);
void AssignSfxVolGroups(void);
void LoadSoundVolumeTables(void);
void InitSound(void);
void UpdateAudio(void);
void FreeRaceSounds(void);
void StartRaceMusic(void);
void PlayRetireMusic(void);
void PauseAllSfxAndMusic(void);
void ResumeAllSfxAndMusic(void);
void SetSoundOutputMode(u8 mode);
void SetMusicAndSfxVolume(s32 musicVol, s32 sfxVol);
u32 PlaySfx(u16 fxId, s16 volume, u8 pan);
u32 StartSfxWithVolume(u16 fxId, u8 vol, s16 volume, u8 pan);
u32 UploadToAram(void* src, u32 size);
void* ReadFromAram(void* dst, u32 aramAddr, u32 size, u8 useCurrHeap);

#endif // WR_WRSOUND_H
