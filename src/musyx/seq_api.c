#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

u32 SndSeqGetValid(SND_SEQID seqId) {
    return SeqGetPrivateId(seqId) != -1;
}

void SndSeqStop(SND_SEQID seqId) {
    HwDisableIrq();
    SeqStop(seqId);
    HwEnableIrq();
}

void SndSeqSpeed(SND_SEQID seqId, u16 speed) {
    HwDisableIrq();
    SeqSpeed(seqId, speed);
    HwEnableIrq();
}

void SndSeqContinue(SND_SEQID seqId) {
    HwDisableIrq();
    SeqContinue(seqId);
    HwEnableIrq();
}

void SndSeqMute(SND_SEQID seqId, u32 mask1, u32 mask2) {
    HwDisableIrq();
    SeqMute(seqId, mask1, mask2);
    HwEnableIrq();
}

void SndSeqVolume(u8 volume, u16 time, SND_SEQID seqId, u8 mode) {
    HwDisableIrq();
    SeqVolume(volume, time, seqId, mode);
    HwEnableIrq();
}

u16 SeqGetMIDIPriority(u8 set, u8 channel) {
    return SeqMIDIPriority[set][channel];
}

#ifdef __cplusplus
}
#endif
