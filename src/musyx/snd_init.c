#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

static s32 DoInit(u32 mixFrq, u32 aramSize, u8 numVoices) {
    s32 ret;

    MUSY_DEBUG("\nMusyX software initialization...\nBuild Date: %s %s\n\n", __DATE__, __TIME__);
    ret = 0;
    DataInitStack();
    DataInit(0, aramSize);
    SeqInit();
    SynthIdleWaitActive = 0;
    SynthInit(mixFrq, numVoices);
    StreamInit();
    S3dInit();
    SndActive = 1;
    MUSY_DEBUG("MusyX logic is initialized.\n\n");
    return ret;
}

s32 SndInit(u8 voices, u8 music, u8 sfx, u32 flags, u32 aramSize) {
    s32 ret;
    u32 frq;

    MUSY_DEBUG("Entering sndInit()\n\n");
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
    MUSY_DEBUG("Leaving sndInit().\n\n");
    return ret;
}

void SndQuit(void) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwExit();
    DataExit();
    S3dExit();
    SynthExit();
    SndActive = 0;
}

#ifdef __cplusplus
}
#endif
