#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

static s32 DoInit(u32 mixFrq, u32 aramSize, u8 numVoices) {
    s32 ret = 0;

    DataInitStack();
    DataInit(0, aramSize);
    SeqInit();
    SynthIdleWaitActive = 0;
    SynthInit(mixFrq, numVoices);
    StreamInit();
    S3dInit();
    SndActive = 1;
    return ret;
}

s32 SndInit(u8 voices, u8 music, u8 sfx, u32 flags, u32 aramSize) {
    s32 ret;
    u32 frq;

    SndActive = 0;
    if (voices <= 64) {
        SynthInfo.voiceNum = voices;
    } else {
        SynthInfo.voiceNum = 64;
    }
    SynthInfo.maxMusic = music;
    SynthInfo.maxSFX = sfx;
    frq = 32000;
    ret = HwInit(&frq, SynthInfo.voiceNum, flags);
    if (ret == 0) {
        ret = DoInit(32000, aramSize, SynthInfo.voiceNum);
    }
    return ret;
}

void SndQuit(void) {
    HwExit();
    DataExit();
    S3dExit();
    SynthExit();
    SndActive = 0;
}

#ifdef __cplusplus
}
#endif
