#include "types.h"

// Announcer voice queue: priority-sorted doubly-linked list over a pool of entries.

typedef struct VoiceQueueEntry {
    u16 fxId;          // 0xFFFF = free slot
    u16 sndFlag0Value; // written to MusyX flag 0 right before playing
    u16 priority;      // queue is sorted by descending priority
    u16 timeout;
    u16 flags;
    u16 delay;
    u16 delayCounter;
    u32 voiceId; // 0x10, 0xFFFFFFFF when not playing
    struct VoiceQueueEntry* next;
    struct VoiceQueueEntry* prev;
} VoiceQueueEntry;

typedef struct VoiceQueue {
    VoiceQueueEntry* head;
    VoiceQueueEntry* tail;
    u32 fxIdBase;
    u32 fxCount;
    u32 flags;
    s32 idleCountdownMaybe;
    s32 idleFxIdMaybe;
    VoiceQueueEntry pool[15];
} VoiceQueue;

typedef struct JetSki {
    u8 unk0[0x108C];
    u16 dolphinMode;
    u8 unk108E[0x119C - 0x108E];
} JetSki;

typedef struct CharacterVoices {
    u32 unk0[3];
    u32 turboStartFxId; // 0x0C
    u32 unk10[2];
} CharacterVoices;

extern s32 VoiceVolSetting;
extern s16 TransitionStateMaybe;
extern JetSki JetSkis[];
extern u8 lbl_806912F0;
extern const CharacterVoices lbl_8016DC28[];

void* memset(void* dst, int c, u32 n);
u32 PlaySfx(u16 fxId, s16 volume, u8 pan);
BOOL SndFXKeyOff(u32 vid);
u32 SndFXCheck(u32 vid);
BOOL SndFXAssignVolGroup2FXId(u16 fid, u8 vGroup);
s32 SndReadFlag(u8 num);
s32 SndWriteFlag(u8 num, s32 value);

VoiceQueue VoiceSfxQueue;

void InitSoundQueue(u32 fxIdBase, u32 fxCount, s32 idleFxId, u32 flags) {
    s32 i;
    u32 j;

    memset(&VoiceSfxQueue, 0, sizeof(VoiceSfxQueue));
    for (i = 0; i < 15; i++) {
        VoiceSfxQueue.pool[i].fxId = 0xFFFF;
        VoiceSfxQueue.pool[i].voiceId = 0xFFFFFFFF;
    }
    VoiceSfxQueue.flags = flags;
    VoiceSfxQueue.fxIdBase = fxIdBase;
    VoiceSfxQueue.fxCount = fxCount;
    if (idleFxId & 0x80000000) {
        if (idleFxId == -1) {
            VoiceSfxQueue.idleFxIdMaybe = idleFxId;
        } else {
            VoiceSfxQueue.idleFxIdMaybe = idleFxId & 0xFFFF;
        }
    } else {
        VoiceSfxQueue.idleFxIdMaybe = idleFxId + VoiceSfxQueue.fxIdBase;
    }
    if (!(VoiceSfxQueue.flags & 0x10)) {
        for (j = 0; j < fxCount; j++) {
            SndFXAssignVolGroup2FXId(j + fxIdBase, 4);
        }
    }
    SndWriteFlag(1, 0);
    SndWriteFlag(2, 0);
    SndWriteFlag(4, 0);
}

void SoundQueueInsertBefore(VoiceQueue* queue, VoiceQueueEntry* beforeEntry, VoiceQueueEntry* newEntry) {
    newEntry->delayCounter = 0;
    if (beforeEntry == NULL) {
        if (queue->tail == NULL) {
            queue->head = newEntry;
            queue->tail = newEntry;
            newEntry->prev = NULL;
            newEntry->next = NULL;
        } else {
            queue->tail->next = newEntry;
            newEntry->prev = queue->tail;
            newEntry->next = NULL;
            queue->tail = newEntry;
        }
    } else if (beforeEntry == queue->head) {
        queue->head->prev = newEntry;
        newEntry->next = queue->head;
        newEntry->prev = NULL;
        queue->head = newEntry;
    } else {
        beforeEntry->prev->next = newEntry;
        newEntry->prev = beforeEntry->prev;
        beforeEntry->prev = newEntry;
        newEntry->next = beforeEntry;
    }
}

void SoundQueueUnlink(VoiceQueue* queue, VoiceQueueEntry* entry) {
    if (entry->next != NULL) {
        if (entry->prev != NULL) {
            entry->prev->next = entry->next;
            entry->next->prev = entry->prev;
            entry->fxId = 0xFFFF;
        } else {
            queue->head = entry->next;
            entry->next->prev = NULL;
            entry->fxId = 0xFFFF;
        }
    } else if (entry->prev != NULL) {
        queue->tail = entry->prev;
        entry->prev->next = NULL;
        entry->fxId = 0xFFFF;
    } else {
        queue->head = NULL;
        queue->tail = NULL;
        entry->fxId = 0xFFFF;
    }
}

static VoiceQueueEntry* SoundQueueNewEntry(VoiceQueue* queue, u16 fxId, u16 sndFlag0Value, u16 priority, u16 delay,
                                           u16 timeout, u16 flags) {
    s32 i;

    for (i = 0; i < 15; i++) {
        if (queue->pool[i].fxId == 0xFFFF) {
            VoiceQueueEntry* entry = &queue->pool[i];
            entry->fxId = fxId;
            entry->delay = delay;
            entry->timeout = timeout;
            entry->priority = priority;
            entry->sndFlag0Value = sndFlag0Value;
            entry->flags = flags;
            entry->voiceId = 0xFFFFFFFF;
            return entry;
        }
    }
    return NULL;
}

void QueueVoiceSfx(u32 fxId, u16 sndFlag0Value, u16 priority, u16 delay, u16 timeout, u32 flags) {
    VoiceQueueEntry* entry;
    VoiceQueueEntry* newEntry;
    u16 fl;
    s32 volumeScale;
    BOOL replacePlaying;
    BOOL replace;

    if (VoiceSfxQueue.flags & 1) {
        VoiceSfxQueue.flags &= ~1;
        VoiceSfxQueue.flags |= 2;
    } else if (VoiceSfxQueue.flags & 2) {
        return;
    }
    if (fxId == 0xFFFFFFFF) {
        return;
    }
    if (!(fxId & 0x80000000)) {
        fxId += VoiceSfxQueue.fxIdBase;
    }
    fl = flags;
    fxId &= 0xFFFF;
    if (flags & 8) {
        if (fl & 0x8000) {
            volumeScale = (fl >> 8) & 0x7F;
            PlaySfx(fxId, -VoiceVolSetting * volumeScale / 0x7F, 0x40);
        } else {
            PlaySfx(fxId, -VoiceVolSetting, 0x40);
        }
        return;
    }

    replacePlaying = fl & 1;
    replace = FALSE;
    if (fl & 0x10) {
        SndFXAssignVolGroup2FXId(fxId, 0xFE);
    }
    for (entry = VoiceSfxQueue.head; entry != NULL; entry = entry->next) {
        if ((fl & 0x40) && entry->fxId == fxId) {
            return;
        }
        if (entry->voiceId != 0xFFFFFFFF) {
            if (replacePlaying && priority == entry->priority) {
                replace = TRUE;
                break;
            }
        } else {
            if (priority > entry->priority) {
                break;
            }
            if (priority == entry->priority) {
                replace = TRUE;
                break;
            }
        }
    }
    if (!replace) {
        newEntry = SoundQueueNewEntry(&VoiceSfxQueue, fxId, sndFlag0Value, priority, delay, timeout, flags);
        if (newEntry != NULL) {
            SoundQueueInsertBefore(&VoiceSfxQueue, entry, newEntry);
        }
    } else {
        SndFXKeyOff(entry->voiceId);
        entry->fxId = fxId;
        entry->delay = delay;
        entry->timeout = timeout;
        entry->priority = priority;
        entry->sndFlag0Value = sndFlag0Value;
        entry->flags = flags;
        entry->voiceId = 0xFFFFFFFF;
    }
}


// Non-matching: entry->flags is loaded into r3 instead of r4
void UpdateSoundQueue(void) {
    VoiceQueueEntry* entry;
    VoiceQueueEntry* next;
    BOOL idle = FALSE;
    s32 volume;
    s32 volumeScale;

    if (TransitionStateMaybe != -1) {
        return;
    }
    if (VoiceSfxQueue.head != NULL) {
        entry = VoiceSfxQueue.head;
        if (entry->voiceId == 0xFFFFFFFF) {
            if (entry->delayCounter >= entry->delay) {
                volume = -VoiceVolSetting;
                SndWriteFlag(0, entry->sndFlag0Value);
                if (entry->flags & 4) {
                    SndWriteFlag(1, 0);
                    if (VoiceSfxQueue.idleCountdownMaybe > 0) {
                        VoiceSfxQueue.idleCountdownMaybe = 1;
                        idle = TRUE;
                    }
                } else {
                    if (VoiceSfxQueue.idleCountdownMaybe <= 0) {
                        SndWriteFlag(1, 1);
                    } else {
                        SndWriteFlag(1, 0);
                    }
                    if (VoiceSfxQueue.idleCountdownMaybe > 0) {
                        VoiceSfxQueue.idleCountdownMaybe = -2;
                    } else {
                        VoiceSfxQueue.idleCountdownMaybe = 2;
                    }
                }
                if (entry->flags & 0x80) {
                    volume = 0x7F;
                }
                if (entry->flags & 0x8000) {
                    volumeScale = (entry->flags >> 8) & 0x7F;
                    entry->voiceId = PlaySfx(entry->fxId, volume * volumeScale / 0x7F, 0x40);
                } else {
                    entry->voiceId = PlaySfx(entry->fxId, volume, 0x40);
                }
            } else {
                entry->delayCounter++;
                idle = TRUE;
            }
        } else {
            if (!(entry->flags & 4) && SndReadFlag(1) == 1) {
                entry->flags |= 4;
                if (VoiceSfxQueue.idleCountdownMaybe < 0) {
                    VoiceSfxQueue.idleCountdownMaybe = 1;
                    idle = TRUE;
                } else {
                    VoiceSfxQueue.idleCountdownMaybe = 0;
                }
            }
            if (VoiceSfxQueue.idleCountdownMaybe < 0) {
                VoiceSfxQueue.idleCountdownMaybe = -VoiceSfxQueue.idleCountdownMaybe;
            }
            entry->voiceId = SndFXCheck(entry->voiceId);
            if (entry->voiceId == 0xFFFFFFFF) {
                SoundQueueUnlink(&VoiceSfxQueue, entry);
            }
        }
        if (VoiceSfxQueue.head != NULL) {
            for (entry = VoiceSfxQueue.head->next; entry != NULL; entry = next) {
                next = entry->next;
                if (entry->timeout != 0) {
                    entry->timeout--;
                    if (entry->timeout == 0) {
                        SoundQueueUnlink(&VoiceSfxQueue, entry);
                    }
                }
                if (!(entry->flags & 0x20) && entry->delayCounter < entry->delay) {
                    entry->delayCounter++;
                }
            }
        }
    } else {
        idle = TRUE;
    }
    if (idle && VoiceSfxQueue.idleCountdownMaybe != 0) {
        VoiceSfxQueue.idleCountdownMaybe--;
        if (VoiceSfxQueue.idleCountdownMaybe == 0 && VoiceSfxQueue.idleFxIdMaybe >= 0) {
            SndWriteFlag(1, 1);
            PlaySfx(VoiceSfxQueue.idleFxIdMaybe, -VoiceVolSetting, 0x40);
        }
    }
}












BOOL IsSoundQueueEmpty(void) {
    return VoiceSfxQueue.head == NULL;
}

void AnnounceSplitGapSeconds(s32 gapSeconds) {
    u16 fxId = 0;
    u16 value = 0;

    if (gapSeconds != 0) {
        if (gapSeconds > 0) {
            if (gapSeconds <= 10) {
                value = gapSeconds;
                fxId = 6;
            }
        } else {
            gapSeconds = -gapSeconds;
            if (gapSeconds > 10) {
                value = 4;
            } else {
                fxId = 7;
                value = gapSeconds;
            }
        }
    }
    if (fxId != 0) {
        QueueVoiceSfx(fxId, value - 1, 3, 0, 0, 0x40);
    }
}

void PlayTurboStartSfx(s32 characterId) {
    if (!JetSkis[0].dolphinMode) {
        PlaySfx(0x60, 0x7F, 0x40);
    }
    if (!lbl_806912F0) {
        QueueVoiceSfx(0x17, 0, 8, 0, 1, 0xC);
    } else {
        QueueVoiceSfx(lbl_8016DC28[characterId].turboStartFxId, 0, 8, 0, 1, 0xC);
    }
}

void ResetSoundQueue(void) {
    InitSoundQueue(VoiceSfxQueue.fxIdBase, VoiceSfxQueue.fxCount, VoiceSfxQueue.idleFxIdMaybe | 0x80000000,
                   VoiceSfxQueue.flags & ~3);
}

void StopSoundQueueHeadEntry(void) {
    VoiceQueueEntry* head = VoiceSfxQueue.head;

    if (head != NULL && head->voiceId != 0xFFFFFFFF) {
        SndFXKeyOff(head->voiceId);
    }
}

void FlushSoundQueue(void) {
    VoiceQueueEntry* entry;
    VoiceQueueEntry* next;

    if (!(VoiceSfxQueue.flags & 3)) {
        VoiceSfxQueue.flags |= 1;
        if (VoiceSfxQueue.head != NULL) {
            entry = VoiceSfxQueue.head;
            if (entry->voiceId != 0xFFFFFFFF) {
                SndFXKeyOff(entry->voiceId);
            }
            while (entry != NULL) {
                next = entry->next;
                SoundQueueUnlink(&VoiceSfxQueue, entry);
                entry = next;
            }
        }
    }
}
