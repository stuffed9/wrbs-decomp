#ifndef WR_WRSOUNDQUEUE_H
#define WR_WRSOUNDQUEUE_H

// Functions of wrSoundQueue.c.

#include <dolphin.h>

typedef struct VoiceQueue VoiceQueue;
typedef struct VoiceQueueEntry VoiceQueueEntry;

void InitSoundQueue(u32 fxIdBase, u32 fxCount, s32 idleFxId, u32 flags);
void SoundQueueInsertBefore(VoiceQueue* queue, VoiceQueueEntry* beforeEntry, VoiceQueueEntry* newEntry);
void SoundQueueUnlink(VoiceQueue* queue, VoiceQueueEntry* entry);
void QueueVoiceSfx(u32 fxId, u16 sndFlag0Value, u16 priority, u16 delay, u16 timeout, u32 flags);
void UpdateSoundQueue(void);
BOOL IsSoundQueueEmpty(void);
void AnnounceSplitGapSeconds(s32 gapSeconds);
void PlayTurboStartSfx(s32 characterId);
void ResetSoundQueue(void);
void StopSoundQueueHeadEntry(void);
void FlushSoundQueue(void);

#endif // WR_WRSOUNDQUEUE_H
