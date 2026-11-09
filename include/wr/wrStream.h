#ifndef WR_WRSTREAM_H
#define WR_WRSTREAM_H

// Functions of wrStream.c.

#include <dolphin.h>

typedef struct AdpHistory AdpHistory;
typedef struct AudioStream AudioStream;

void StreamCopyChannelSamples(AudioStream* s, void* dest, u32 samples, u32 channel);
u32 StreamSndUpdateCallback(void* buffer1, u32 len1, void* buffer2, u32 len2, u32 user);
void StreamAlloc(u8 volume);
void SetStreamVolume(s32 volume);
void StreamOpen(char* path, u32 offset, u32 length, u32 flags, s32 volume, u32 frequency);
void StreamActivate(void);
void StreamAdpReadCallback(s32 result, DVDFileInfo* fileInfo);
void StreamPcmReadCallback(s32 result, DVDFileInfo* fileInfo);
void StreamRequestNextBlock(void);
BOOL IsStreamFinished(void);
void StreamDeactivate(void);
void StreamFree(void);
s32 AdpPredict(s16 predictor, s32 h1, s32 h2);
s16 AdpClampSample(s32 sample);
void AdpResetHistory(AdpHistory* hist);
int AdpDecodeStereo(AdpHistory* hist, u8* src, int size, s16* outL, s16* outR, u8 volume);

#endif // WR_WRSTREAM_H
