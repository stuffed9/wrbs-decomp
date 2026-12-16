#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

u32 sndFXCtrl(SND_VOICEID vid, u8 ctrl, u8 value) {
    u32 ret;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    ret = synthFXSetCtrl(vid, ctrl, value);
    hwEnableIrq();
    return ret;
}

u32 sndFXCtrl14(SND_VOICEID vid, u8 ctrl, u16 value) {
    u32 ret;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    ret = synthFXSetCtrl14(vid, ctrl, value);
    hwEnableIrq();
    return ret;
}

u32 sndFXKeyOff(SND_VOICEID vid) {
    u32 ret;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    ret = synthSendKeyOff(vid);
    hwEnableIrq();
    return ret;
}

SND_VOICEID sndFXStartParaInfo(SND_FXID fid, u8 vol, u8 pan, u8 studio, SND_PARAMETER_INFO* paraInfo) {
    SND_VOICEID vid;
    u8 i;
    SND_PARAMETER* pPtr;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    vid = synthFXStart(fid, vol, pan, studio, synthITDDefault[studio].sfx);
    if (vid != 0xFFFFFFFF) {
        MUSY_ASSERT_MSG(paraInfo != NULL, "Parameter pointer must not be NULL.");
        for (pPtr = paraInfo->paraArray, i = 0; i < paraInfo->numPara; ++pPtr, ++i) {
            if (pPtr->ctrl < 0x40 || pPtr->ctrl == 0x80 || pPtr->ctrl == 0x84) {
                MUSY_ASSERT_MSG(pPtr->paraData.value14 <= 0x3FFF, "Hires MIDI controller value out of range.");
                synthFXSetCtrl14(vid, pPtr->ctrl, pPtr->paraData.value14);
            } else {
                MUSY_ASSERT_MSG(pPtr->paraData.value7 <= 0x7F, "Lores MIDI controller value out of range.");
                synthFXSetCtrl(vid, pPtr->ctrl, pPtr->paraData.value7);
            }
        }
    }
    hwEnableIrq();
    return vid;
}

SND_VOICEID sndFXCheck(SND_VOICEID vid) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    return vidGetInternalId(vid) != 0xFFFFFFFF ? vid : 0xFFFFFFFF;
}

s32 sndReadFlag(u8 num) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    return synthGlobalVariable[num & 15];
}

s32 sndWriteFlag(u8 num, s32 value) {
    s32 old;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    num &= 15;
    hwDisableIrq();
    old = synthGlobalVariable[num];
    synthGlobalVariable[num] = value;
    hwEnableIrq();
    return old;
}

void sndSilence(void) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    seqKillAllInstances();
    s3dKillAllEmitter();
    synthKillAllVoices(FALSE);
    hwEnableIrq();
}

u32 sndIsIdle(void) {
    u32 i;
    u8 flag;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    flag = 0;
    synthIdleWaitActive = TRUE;
    if (hwGlobalActivity() == FALSE) {
        for (i = 0; i < synthInfo.voiceNum; ++i) {
            flag |= hwIsActive(i);
        }
    } else {
        flag = 1;
    }
    synthIdleWaitActive = FALSE;
    return flag == 0;
}

u32 sndFXAssignVolGroup2FXId(SND_FXID fid, u8 vGroup) {
    FX_TAB* fx;
    u32 ret;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    ret = FALSE;
    hwDisableIrq();
    if ((fx = dataGetFX(fid)) != NULL) {
        if (vGroup != 0xFE) {
            fx->vGroup = vGroup;
            synthSetMusicVolumeType(vGroup, 3);
        } else {
            fx->vGroup = 0x1F;
        }
        ret = TRUE;
    } else {
        MUSY_DEBUG("FX ID=%d could not be found in FX table.", fid);
    }
    hwEnableIrq();
    return ret;
}

void sndVolume(u8 volume, u16 time, u8 volGroup) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    synthVolume(volume, time, volGroup, 0, 0xFFFFFFFF);
    hwEnableIrq();
}

void sndMasterVolume(u8 volume, u16 time, u8 music, u8 fx) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    if (music) {
        synthVolume(volume, time, 0x15, 0, 0xFFFFFFFF);
    }
    if (fx) {
        synthVolume(volume, time, 0x16, 0, 0xFFFFFFFF);
    }
    hwEnableIrq();
}

void sndOutputMode(SND_OUTPUTMODE mode) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    switch (mode) {
    case SND_OUTPUTMODE_MONO:
        synthIsMono = TRUE;
        synthHasSurround = FALSE;
        hwDisableHRTF();
        break;
    case SND_OUTPUTMODE_STEREO:
        synthIsMono = FALSE;
        synthHasSurround = FALSE;
        hwDisableHRTF();
        break;
    case SND_OUTPUTMODE_SURROUND:
        synthIsMono = FALSE;
        synthHasSurround = TRUE;
        hwDisableHRTF();
        break;
    default:
        MUSY_ASSERT_MSG(FALSE, "Unsupported outputmode selected.");
        break;
    }
}

void sndSetAuxProcessingCallbacks(u8 studio, SND_AUX_CALLBACK auxA, void* userA, u8 midiA, SND_SEQID seqIDA,
                                  SND_AUX_CALLBACK auxB, void* userB, u8 midiB, SND_SEQID seqIDB) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    if (auxA != NULL) {
        if ((synthAuxAMIDI[studio] = midiA) != 0xFF) {
            synthAuxAMIDISet[studio] = seqGetPrivateId(seqIDA);
            synthAuxACallback[studio] = auxA;
            synthAuxAUser[studio] = userA;
        }
    } else {
        synthAuxACallback[studio] = NULL;
        synthAuxAMIDI[studio] = 0xFF;
    }
    if (auxB != NULL) {
        if ((synthAuxBMIDI[studio] = midiB) != 0xFF) {
            synthAuxBMIDISet[studio] = seqGetPrivateId(seqIDB);
            synthAuxBCallback[studio] = auxB;
            synthAuxBUser[studio] = userB;
        }
    } else {
        synthAuxBCallback[studio] = NULL;
        synthAuxBMIDI[studio] = 0xFF;
    }
    hwSetAUXProcessingCallbacks(studio, auxA, userA, auxB, userB);
    hwEnableIrq();
}

void synthActivateStudio(u8 studio, u32 isMaster, u32 type) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    synthAuxACallback[studio] = NULL;
    synthAuxBCallback[studio] = NULL;
    synthAuxAMIDI[studio] = 0xFF;
    synthAuxBMIDI[studio] = 0xFF;
    synthITDDefault[studio].sfx = 0;
    synthITDDefault[studio].music = 0;
    hwEnableIrq();
    hwActivateStudio(studio, isMaster, type);
}

void synthDeactivateStudio(u8 studio) {
    u32 i;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    for (i = 0; i < synthInfo.voiceNum; ++i) {
        if (studio == synthVoice[i].studio) {
            if (synthVoice[i].id != 0xFFFFFFFF) {
                voiceKillSound(synthVoice[i].vidList->vid);
            } else if (hwIsActive(i)) {
                hwOff(i);
            }
        }
    }
    hwDisableIrq();
    synthAuxACallback[studio] = NULL;
    synthAuxBCallback[studio] = NULL;
    synthAuxAMIDI[studio] = 0xFF;
    synthAuxBMIDI[studio] = 0xFF;
    hwEnableIrq();
    hwDeactivateStudio(studio);
}

void synthAddStudioInput(u8 studio, SND_STUDIO_INPUT* in_desc) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwAddInput(studio, in_desc);
}

void synthRemoveStudioInput(u8 studio, SND_STUDIO_INPUT* in_desc) {
    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwRemoveInput(studio, in_desc);
}

#ifdef __cplusplus
}
#endif
