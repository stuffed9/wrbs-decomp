#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

u32 SndFXCtrl(SND_VOICEID vid, u8 ctrl, u8 value) {
    u32 ret;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    ret = SynthFXSetCtrl(vid, ctrl, value);
    HwEnableIrq();
    return ret;
}

u32 SndFXCtrl14(SND_VOICEID vid, u8 ctrl, u16 value) {
    u32 ret;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    ret = SynthFXSetCtrl14(vid, ctrl, value);
    HwEnableIrq();
    return ret;
}

u32 SndFXKeyOff(SND_VOICEID vid) {
    u32 ret;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    ret = SynthSendKeyOff(vid);
    HwEnableIrq();
    return ret;
}

SND_VOICEID SndFXStartParaInfo(SND_FXID fid, u8 vol, u8 pan, u8 studio, SND_PARAMETER_INFO* paraInfo) {
    SND_VOICEID vid;
    u8 i;
    SND_PARAMETER* pPtr;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    vid = SynthFXStart(fid, vol, pan, studio, SynthITDDefault[studio].sfx);
    if (vid != 0xFFFFFFFF) {
        MUSY_ASSERT_MSG(paraInfo != NULL, "Parameter pointer must not be NULL.");
        for (pPtr = paraInfo->paraArray, i = 0; i < paraInfo->numPara; ++pPtr, ++i) {
            if (pPtr->ctrl < 0x40 || pPtr->ctrl == 0x80 || pPtr->ctrl == 0x84) {
                MUSY_ASSERT_MSG(pPtr->paraData.value14 <= 0x3FFF, "Hires MIDI controller value out of range.");
                SynthFXSetCtrl14(vid, pPtr->ctrl, pPtr->paraData.value14);
            } else {
                MUSY_ASSERT_MSG(pPtr->paraData.value7 <= 0x7F, "Lores MIDI controller value out of range.");
                SynthFXSetCtrl(vid, pPtr->ctrl, pPtr->paraData.value7);
            }
        }
    }
    HwEnableIrq();
    return vid;
}

SND_VOICEID SndFXCheck(SND_VOICEID vid) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    return VidGetInternalId(vid) != 0xFFFFFFFF ? vid : 0xFFFFFFFF;
}

s32 SndReadFlag(u8 num) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    return SynthGlobalVariable[num & 15];
}

s32 SndWriteFlag(u8 num, s32 value) {
    s32 old;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    num &= 15;
    HwDisableIrq();
    old = SynthGlobalVariable[num];
    SynthGlobalVariable[num] = value;
    HwEnableIrq();
    return old;
}

void SndSilence(void) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    SeqKillAllInstances();
    S3dKillAllEmitter();
    SynthKillAllVoices(FALSE);
    HwEnableIrq();
}

u32 SndIsIdle(void) {
    u32 i;
    u8 flag;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    flag = 0;
    SynthIdleWaitActive = TRUE;
    if (HwGlobalActivity() == FALSE) {
        for (i = 0; i < SynthInfo.voiceNum; ++i) {
            flag |= HwIsActive(i);
        }
    } else {
        flag = 1;
    }
    SynthIdleWaitActive = FALSE;
    return flag == 0;
}

u32 SndFXAssignVolGroup2FXId(SND_FXID fid, u8 vGroup) {
    FX_TAB* fx;
    u32 ret;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    ret = FALSE;
    HwDisableIrq();
    if ((fx = DataGetFX(fid)) != NULL) {
        if (vGroup != 0xFE) {
            fx->vGroup = vGroup;
            SynthSetMusicVolumeType(vGroup, 3);
        } else {
            fx->vGroup = 0x1F;
        }
        ret = TRUE;
    } else {
        MUSY_DEBUG("FX ID=%d could not be found in FX table.", fid);
    }
    HwEnableIrq();
    return ret;
}

void SndVolume(u8 volume, u16 time, u8 volGroup) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    SynthVolume(volume, time, volGroup, 0, 0xFFFFFFFF);
    HwEnableIrq();
}

void SndMasterVolume(u8 volume, u16 time, u8 music, u8 fx) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    if (music) {
        SynthVolume(volume, time, 0x15, 0, 0xFFFFFFFF);
    }
    if (fx) {
        SynthVolume(volume, time, 0x16, 0, 0xFFFFFFFF);
    }
    HwEnableIrq();
}

void SndOutputMode(SND_OUTPUTMODE mode) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    switch (mode) {
    case SND_OUTPUTMODE_MONO:
        SynthIsMono = TRUE;
        SynthHasSurround = FALSE;
        HwDisableHRTF();
        break;
    case SND_OUTPUTMODE_STEREO:
        SynthIsMono = FALSE;
        SynthHasSurround = FALSE;
        HwDisableHRTF();
        break;
    case SND_OUTPUTMODE_SURROUND:
        SynthIsMono = FALSE;
        SynthHasSurround = TRUE;
        HwDisableHRTF();
        break;
    default:
        MUSY_ASSERT_MSG(FALSE, "Unsupported outputmode selected.");
        break;
    }
}

void SndSetAuxProcessingCallbacks(u8 studio, SND_AUX_CALLBACK auxA, void* userA, u8 midiA, SND_SEQID seqIDA,
                                  SND_AUX_CALLBACK auxB, void* userB, u8 midiB, SND_SEQID seqIDB) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    if (auxA != NULL) {
        if ((SynthAuxAMIDI[studio] = midiA) != 0xFF) {
            SynthAuxAMIDISet[studio] = SeqGetPrivateId(seqIDA);
            SynthAuxACallback[studio] = auxA;
            SynthAuxAUser[studio] = userA;
        }
    } else {
        SynthAuxACallback[studio] = NULL;
        SynthAuxAMIDI[studio] = 0xFF;
    }
    if (auxB != NULL) {
        if ((SynthAuxBMIDI[studio] = midiB) != 0xFF) {
            SynthAuxBMIDISet[studio] = SeqGetPrivateId(seqIDB);
            SynthAuxBCallback[studio] = auxB;
            SynthAuxBUser[studio] = userB;
        }
    } else {
        SynthAuxBCallback[studio] = NULL;
        SynthAuxBMIDI[studio] = 0xFF;
    }
    HwSetAuxProcessingCallbacks(studio, auxA, userA, auxB, userB);
    HwEnableIrq();
}

void SynthActivateStudio(u8 studio, u32 isMaster, u32 type) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    SynthAuxACallback[studio] = NULL;
    SynthAuxBCallback[studio] = NULL;
    SynthAuxAMIDI[studio] = 0xFF;
    SynthAuxBMIDI[studio] = 0xFF;
    SynthITDDefault[studio].sfx = 0;
    SynthITDDefault[studio].music = 0;
    HwEnableIrq();
    HwActivateStudio(studio, isMaster, type);
}

void SynthDeactivateStudio(u8 studio) {
    u32 i;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    for (i = 0; i < SynthInfo.voiceNum; ++i) {
        if (studio == SynthVoice[i].studio) {
            if (SynthVoice[i].id != 0xFFFFFFFF) {
                VoiceKillSound(SynthVoice[i].vidList->vid);
            } else if (HwIsActive(i)) {
                HwOff(i);
            }
        }
    }
    HwDisableIrq();
    SynthAuxACallback[studio] = NULL;
    SynthAuxBCallback[studio] = NULL;
    SynthAuxAMIDI[studio] = 0xFF;
    SynthAuxBMIDI[studio] = 0xFF;
    HwEnableIrq();
    HwDeactivateStudio(studio);
}

void SynthAddStudioInput(u8 studio, SND_STUDIO_INPUT* in_desc) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwAddInput(studio, in_desc);
}

void SynthRemoveStudioInput(u8 studio, SND_STUDIO_INPUT* in_desc) {
    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwRemoveInput(studio, in_desc);
}

#ifdef __cplusplus
}
#endif
