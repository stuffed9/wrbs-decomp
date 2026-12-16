#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

static s32 DoInit(u32 mixFrq, u32 aramSize, u8 numVoices) {
    s32 ret;

    MUSY_DEBUG("\nMusyX software initialization...\nBuild Date: %s %s\n\n", __DATE__, __TIME__);
    ret = 0;
    dataInitStack();
    dataInit(0, aramSize);
    seqInit();
    synthIdleWaitActive = 0;
    synthInit(mixFrq, numVoices);
    streamInit();
    s3dInit();
    sndActive = 1;
    MUSY_DEBUG("MusyX logic is initialized.\n\n");
    return ret;
}

s32 sndInit(u8 voices, u8 music, u8 sfx, u32 flags, u32 aramSize) {
    s32 ret;
    u32 frq;

    MUSY_DEBUG("Entering sndInit()\n\n");
    sndActive = 0;
    if (voices <= 64) {
        synthInfo.voiceNum = voices;
    } else {
        synthInfo.voiceNum = 64;
    }
    synthInfo.maxMusic = music;
    synthInfo.maxSFX = sfx;
    frq = 32000;
    ret = hwInit(&frq, synthInfo.voiceNum, flags);
    if (ret == 0) {
        ret = DoInit(32000, aramSize, synthInfo.voiceNum);
    }
    MUSY_DEBUG("Leaving sndInit().\n\n");
    return ret;
}

void sndQuit(void) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwExit();
    dataExit();
    s3dExit();
    synthExit();
    sndActive = 0;
}

#ifdef __cplusplus
}
#endif
