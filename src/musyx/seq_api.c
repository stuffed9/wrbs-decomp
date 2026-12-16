#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

u32 sndSeqGetValid(SND_SEQID seqId) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    return seqGetPrivateId(seqId) != -1;
}

void sndSeqStop(SND_SEQID seqId) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    seqStop(seqId);
    hwEnableIrq();
}

void sndSeqSpeed(SND_SEQID seqId, u16 speed) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    seqSpeed(seqId, speed);
    hwEnableIrq();
}

void sndSeqContinue(SND_SEQID seqId) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    seqContinue(seqId);
    hwEnableIrq();
}

void sndSeqMute(SND_SEQID seqId, u32 mask1, u32 mask2) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    seqMute(seqId, mask1, mask2);
    hwEnableIrq();
}

void sndSeqVolume(u8 volume, u16 time, SND_SEQID seqId, u8 mode) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    seqVolume(volume, time, seqId, mode);
    hwEnableIrq();
}

u16 seqGetMIDIPriority(u8 set, u8 channel) {
    return seqMIDIPriority[set][channel];
}

#ifdef __cplusplus
}
#endif
