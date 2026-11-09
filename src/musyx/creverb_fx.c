#include <musyx_internal.h>

void SndAuxCallbackReverbSTD(u8 reason, SND_AUX_INFO* info, void* user) {
    SND_AUX_REVERBSTD* rev = user;

    switch ((s32)reason) {
    case 0:
        if (rev->tempDisableFX == 0) {
            ReverbSTDCallback(info->data.bufferUpdate.left, info->data.bufferUpdate.right,
                              info->data.bufferUpdate.surround, rev);
        }
        break;
    case 1:
        break;
    }
}

// TODO: the original loads the five settings through r31 (the saved copy of rev), we load them through r3.
u32 SndAuxCallbackUpdateSettingsReverbSTD(SND_AUX_REVERBSTD* rev) {
    rev->tempDisableFX = 1;
    ReverbSTDModify(rev->coloration, rev->time, rev->mix, rev->damping, rev->preDelay);
    rev->tempDisableFX = 0;
    return 1;
}

void SndAuxCallbackPrepareReverbSTD(SND_AUX_REVERBSTD* rev) {
    rev->tempDisableFX = 0;
    ReverbSTDCreate(rev->coloration, rev->time, rev->mix, rev->damping, rev->preDelay);
}
