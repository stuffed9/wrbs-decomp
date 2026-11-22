#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

void SndAuxCallbackReverbSTD(u8 reason, SND_AUX_INFO* info, void* user) {
    SND_AUX_REVERBSTD* rev = (SND_AUX_REVERBSTD*)user;

    switch ((s32)reason) {
    case 0:
        if (rev->tempDisableFX == 0) {
            ReverbSTDCallback(info->data.bufferUpdate.left, info->data.bufferUpdate.right,
                              info->data.bufferUpdate.surround, &rev->rv);
        }
        break;
    case 1:
        break;
    default:
        MUSY_ASSERT(FALSE);
        break;
    }
}

u32 SndAuxCallbackUpdateSettingsReverbSTD(SND_AUX_REVERBSTD* rev) {
    rev->tempDisableFX = 1;
    ReverbSTDModify(&rev->rv, rev->coloration, rev->time, rev->mix, rev->damping, rev->preDelay);
    rev->tempDisableFX = 0;
    return 1;
}

void SndAuxCallbackPrepareReverbSTD(SND_AUX_REVERBSTD* rev) {
    rev->tempDisableFX = 0;
    ReverbSTDCreate(&rev->rv, rev->coloration, rev->time, rev->mix, rev->damping, rev->preDelay);
}

#ifdef __cplusplus
}
#endif
