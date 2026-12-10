#ifndef WR_WRSOUND_H
#define WR_WRSOUND_H

// Functions of wrSound.c.

#include <dolphin.h>
#include <musyx.h>
#include <wr/wrRaceSfx.h>

void* AXFXAllocFunction(u32 size);
void AXFXFreeFunction(void* addr);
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

extern SND_AUX_REVERBSTD AuxReverbStd;
extern s32 SoundMode;
extern s32 MusicVolSetting;
extern s32 SfxVolSetting;
extern u8 WeatherSoundParams[8];
extern s32 RaceMusicActive;
extern SfxGroup* RainSfxLoopGroupData;
extern u32* GroupOffsets;
extern s32 SfxNumGroupNames;
extern s32 SfxNumFx;
extern u8* SoundDefaultVolumes;
extern char** SfxGroupNames;
extern OSHeapHandle SoundHeap;

#endif // WR_WRSOUND_H
