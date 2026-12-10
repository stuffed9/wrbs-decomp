#ifndef WR_WRSOUNDQUEUE_H
#define WR_WRSOUNDQUEUE_H

// Functions of wrSoundQueue.c.

#include <dolphin.h>

typedef struct VoiceQueue VoiceQueue;
typedef struct VoiceQueueEntry VoiceQueueEntry;

// The voice clips of one character
typedef struct CharacterVoices {
    u32 unk0[3];
    u32 turboStartFxId; // 0x0C
    u32 unk10; // 0x10: said when a wall hit is predicted at speed (ComputeRiderLeanPoseBlendMaybe)
    u32 unk14; // 0x14
} CharacterVoices;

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

extern s32 VoiceVolSetting;
extern u8 MultiPitCrewLoaded; // the shared voice bank (multiplayer, tutorial): some voices come from CharacterVoices

#endif // WR_WRSOUNDQUEUE_H
