#include "types.h"

typedef struct SoundQueue {
    u8 unk0[0x8];
    s32 fxIdBase;      // 0x08
    u32 fxCount;       // 0x0C
    u32 flags;         // 0x10
    u8 unk14[0x4];
    u32 idleFxIdMaybe; // 0x18
    u8 unk1C[0x1C0 - 0x1C];
} SoundQueue;

extern SoundQueue VoiceSfxQueue;

void InitSoundQueue(s32 fxIdBase, u32 fxCount, u32 idleFxId, u32 flags);

void ResetSoundQueue(void) {
    InitSoundQueue(VoiceSfxQueue.fxIdBase, VoiceSfxQueue.fxCount, VoiceSfxQueue.idleFxIdMaybe | 0x80000000,
                   VoiceSfxQueue.flags & ~3);
}
