#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

// Older than the 2.0 hardware.c: no salMaxStudioNum, no virtual samples and no profiling.

u8 SalTimeOffset;
SND_HOOKS salHooks;
u8 SalNumVoices;
u8 SalAuxFrame;
u8 SalFrame;

static volatile const u16 ItdOffTab[128] = {
    0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  1,  1,  1,  1,  1,  1,  1,  2,  2,  2,  2,
    2,  3,  3,  3,  3,  3,  4,  4,  4,  4,  5,  5,  5,  6,  6,  6,  7,  7,  7,  8,  8,  8,
    9,  9,  9,  10, 10, 10, 11, 11, 12, 12, 12, 13, 13, 13, 14, 14, 15, 15, 15, 16, 16, 17,
    17, 17, 18, 18, 19, 19, 19, 20, 20, 20, 21, 21, 22, 22, 22, 23, 23, 23, 24, 24, 24, 25,
    25, 25, 26, 26, 26, 27, 27, 27, 28, 28, 28, 28, 29, 29, 29, 29, 29, 30, 30, 30, 30, 30,
    31, 31, 31, 31, 31, 31, 31, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32,
};

void StreamCorrectLoops(void);
void SeqHandle(u32 deltaTime);
void SynthHandle(u32 deltaTime);
void S3dHandle(void);
void StreamHandle(void);
void DCStoreRange(void* addr, u32 nBytes);

void HwSetTimeOffset(u8 offset);
void HwSetSRCType(u32 v, u8 salSRCType);
void HwSetPolyPhaseFilter(u32 v, u8 salCoefSel);
void HwSetITDMode(u32 v, u8 mode);

void Snd_handle_irq(void) {
    u8 r;
    u8 i;
    u8 v;

    if (SndActive == 0) {
        return;
    }

    StreamCorrectLoops();
    HwIRQEnterCritical();
    SalCtrlDsp((u16*)SalAiGetDest());
    HwIRQLeaveCritical();
    HwIRQEnterCritical();
    SalHandleAuxProcessing();
    HwIRQLeaveCritical();
    HwIRQEnterCritical();
    SalFrame ^= 1;
    SalAuxFrame = (SalAuxFrame + 1) % 3;

    for (v = 0; v < SalNumVoices; ++v) {
        for (i = 0; i < 5; ++i) {
            DspVoice[v].changed[i] = 0;
        }
    }

    HwIRQLeaveCritical();
    for (r = 0; r < 5; ++r) {
        HwIRQEnterCritical();
        HwSetTimeOffset(r);
        SeqHandle(256);
        SynthHandle(256);
        HwIRQLeaveCritical();
    }

    HwIRQEnterCritical();
    S3dHandle();
    HwIRQLeaveCritical();
    HwIRQEnterCritical();
    StreamHandle();
    HwIRQLeaveCritical();
}

s32 HwInit(u32* frq, u16 numVoices, u32 flags) {
    MUSY_DEBUG("Entering hwInit()\n\n");
    HwInitIrq();
    SalFrame = 0;
    SalAuxFrame = 0;
    SalMessageCallback = NULL;
    if (SalInitAi(Snd_handle_irq, flags, frq) != 0) {
        MUSY_DEBUG("salInitAi() is done.\n\n");
        if (SalInitDspCtrl(numVoices, (flags & 1) != 0) != 0) {
            MUSY_DEBUG("salInitDspCtrl() is done.\n\n");
            if (SalInitDsp(flags) != 0) {
                MUSY_DEBUG("salInitDsp() is done.\n\n");
                HwEnableIrq();
                MUSY_DEBUG("Starting AI DMA...\n\n");
                SalStartAi();
                MUSY_DEBUG("hwInit() done.\n\n");
                return 0;
            }
            MUSY_DEBUG("Could not initialize DSP.\n");
        } else {
            MUSY_DEBUG("Could not initialize DSP control logic.\n");
        }
    } else {
        MUSY_DEBUG("Could not initialize AI.\n");
    }
    return -1;
}

void HwExit(void) {
    HwDisableIrq();
    SalExitDsp();
    SalExitDspCtrl();
    SalExitAi();
    HwEnableIrq();
    HwExitIrq();
}

void HwSetTimeOffset(u8 offset) {
    SalTimeOffset = offset;
}

u8 HwGetTimeOffset(void) {
    return SalTimeOffset;
}

u32 HwIsActive(u32 v) {
    return DspVoice[v].state != 0;
}

u32 HwGlobalActivity(void) {
    return FALSE;
}

void HwSetMesgCallback(void (*callback)(u32 mesg, u32 voiceID)) {
    SalMessageCallback = callback;
}

void HwSetPriority(u32 v, u32 prio) {
    DspVoice[v].prio = prio;
}

void HwInitSamplePlayback(u32 v, u16 smpID, void* newsmp, u32 set_defadsr, u32 prio, u32 callbackUserValue,
                          u32 setSRC, u8 itdMode) {
    u8 i;
    u32 bf;

    bf = 0;
    for (i = 0; i <= SalTimeOffset; ++i) {
        bf |= DspVoice[v].changed[i] & 0x20;
        DspVoice[v].changed[i] = 0;
    }

    DspVoice[v].changed[0] = bf;
    DspVoice[v].prio = prio;
    DspVoice[v].mesgCallBackUserValue = callbackUserValue;
    DspVoice[v].flags = 0;
    DspVoice[v].smp_id = smpID;
    DspVoice[v].smp_info = *(SAMPLE_INFO*)newsmp;

    if (set_defadsr != 0) {
        DspVoice[v].adsr.mode = 0;
        DspVoice[v].adsr.data.dls.aTime = 0;
        DspVoice[v].adsr.data.dls.dTime = 0;
        DspVoice[v].adsr.data.dls.sLevel = 0x7FFF;
        DspVoice[v].adsr.data.dls.rTime = 0;
    }

    DspVoice[v].lastUpdate.pitch = 0xFF;
    DspVoice[v].lastUpdate.vol = 0xFF;
    DspVoice[v].lastUpdate.volA = 0xFF;
    DspVoice[v].lastUpdate.volB = 0xFF;

    if (setSRC != 0) {
        HwSetSRCType(v, 0);
        HwSetPolyPhaseFilter(v, 1);
    }

    HwSetITDMode(v, itdMode);
}

void HwRelease(u32 v) {
    switch (DspVoice[v].adsr.mode) {
    case 0:
        DspVoice[v].adsr.data.linear.rTime = 10;
        DspVoice[v].changed[SalTimeOffset] |= 0x40;
        break;
    case 1:
        DspVoice[v].adsr.data.dls.rTime = 10;
        DspVoice[v].changed[SalTimeOffset] |= 0x40;
        break;
    }
}

void HwBreak(u32 v) {
    DspVoice[v].changed[SalTimeOffset] |= 0x20;
}

void HwSetADSR(u32 v, void* _adsr, u8 mode) {
    u32 sl;
    ADSR_INFO* adsr = (ADSR_INFO*)_adsr;

    switch (mode) {
    case 0:
        DspVoice[v].adsr.mode = 0;
        DspVoice[v].adsr.data.linear.aTime = adsr->data.linear.atime;
        DspVoice[v].adsr.data.linear.dTime = adsr->data.linear.dtime;
        if ((sl = adsr->data.linear.slevel << 3) > 0x7FFF) {
            sl = 0x7FFF;
        }
        DspVoice[v].adsr.data.linear.sLevel = sl;
        DspVoice[v].adsr.data.linear.rTime = adsr->data.linear.rtime;
        break;
    case 1:
    case 2:
        DspVoice[v].adsr.mode = 1;
        DspVoice[v].adsr.data.dls.aMode = 0;
        if (mode == 1) {
            DspVoice[v].adsr.data.dls.aTime = AdsrConvertTimeCents(adsr->data.dls.atime) & 0xFFFF;
            DspVoice[v].adsr.data.dls.dTime = AdsrConvertTimeCents(adsr->data.dls.dtime) & 0xFFFF;
            sl = adsr->data.dls.slevel >> 2;
            if (sl > 0x3FF) {
                sl = 0x3FF;
            }
            DspVoice[v].adsr.data.dls.sLevel = 193 - DspScale2IndexTab[sl];
        } else {
            DspVoice[v].adsr.data.dls.aTime = adsr->data.dls.atime & 0xFFFF;
            DspVoice[v].adsr.data.dls.dTime = adsr->data.dls.dtime & 0xFFFF;
            DspVoice[v].adsr.data.dls.sLevel = adsr->data.dls.slevel;
        }
        DspVoice[v].adsr.data.dls.rTime = adsr->data.dls.rtime;
        break;
    }

    DspVoice[v].changed[0] |= 0x10;
}

void HwSetStreamLoopPS(u32 v, u8 ps) {
    DspVoice[v].streamLoopPS = ps;
}

void HwStart(u32 v, u8 studio) {
    DspVoice[v].singleOffset = SalTimeOffset;
    SalActivateVoice(&DspVoice[v], studio);
}

void HwKeyOff(u32 v) {
    DspVoice[v].changed[SalTimeOffset] |= 0x40;
}

void HwSetPitch(u32 v, u16 speed) {
    DSPvoice* dsp_vptr = &DspVoice[v];

    if (speed >= 0x4000) {
        speed = 0x3FFF;
    }

    if (dsp_vptr->lastUpdate.pitch != 0xFF && dsp_vptr->pitch[dsp_vptr->lastUpdate.pitch] == speed * 16) {
        return;
    }

    dsp_vptr->pitch[SalTimeOffset] = speed * 16;
    dsp_vptr->changed[SalTimeOffset] |= 8;
    dsp_vptr->lastUpdate.pitch = SalTimeOffset;
}

void HwSetSRCType(u32 v, u8 salSRCType) {
    static u16 dspSRCType[3] = { 0, 1, 2 };
    DSPvoice* dsp_vptr = &DspVoice[v];

    dsp_vptr->srcTypeSelect = dspSRCType[salSRCType];
    dsp_vptr->changed[0] |= 0x100;
}

void HwSetPolyPhaseFilter(u32 v, u8 salCoefSel) {
    static u16 dspCoefSel[3] = { 0, 1, 2 };
    DSPvoice* dsp_vptr = &DspVoice[v];

    dsp_vptr->srcCoefSelect = dspCoefSel[salCoefSel];
    dsp_vptr->changed[0] |= 0x80;
}

static void SetupITD(DSPvoice* dsp_vptr, u8 pan) {
    dsp_vptr->itdShiftL = ItdOffTab[pan];
    dsp_vptr->itdShiftR = 32 - ItdOffTab[pan];
    dsp_vptr->changed[0] |= 0x200;
}

void HwSetITDMode(u32 v, u8 mode) {
    if (!mode) {
        DspVoice[v].flags |= 0x80000000;
        DspVoice[v].itdShiftL = 16;
        DspVoice[v].itdShiftR = 16;
        return;
    }
    DspVoice[v].flags &= ~0x80000000;
}

#define HwGetITDMode(dsp_vptr) ((dsp_vptr)->flags & 0x80000000)

void HwSetVolume(u32 v, u8 table, f32 vol, u32 pan, u32 span, f32 auxa, f32 auxb) {
    SAL_VOLINFO vi;
    u16 il;
    u16 ir;
    u16 is;
    DSPvoice* dsp_vptr = &DspVoice[v];

    if (vol >= 1.0f) {
        vol = 1.0f;
    }
    if (auxa >= 1.0f) {
        auxa = 1.0f;
    }
    if (auxb >= 1.0f) {
        auxb = 1.0f;
    }

    SalCalcVolume(table, &vi, vol, pan, span, auxa, auxb, HwGetITDMode(dsp_vptr) != 0,
                  DspStudio[dsp_vptr->studio].type == 1);

    il = 32767.0f * vi.volL;
    ir = 32767.0f * vi.volR;
    is = 32767.0f * vi.volS;
    if (dsp_vptr->lastUpdate.vol == 0xFF || dsp_vptr->volL != il || dsp_vptr->volR != ir || dsp_vptr->volS != is) {
        dsp_vptr->volL = il;
        dsp_vptr->volR = ir;
        dsp_vptr->volS = is;
        dsp_vptr->changed[0] |= 1;
        dsp_vptr->lastUpdate.vol = 0;
    }

    il = 32767.0f * vi.volAuxAL;
    ir = 32767.0f * vi.volAuxAR;
    is = 32767.0f * vi.volAuxAS;
    if (dsp_vptr->lastUpdate.volA == 0xFF || dsp_vptr->volLa != il || dsp_vptr->volRa != ir ||
        dsp_vptr->volSa != is) {
        dsp_vptr->volLa = il;
        dsp_vptr->volRa = ir;
        dsp_vptr->volSa = is;
        dsp_vptr->changed[0] |= 2;
        dsp_vptr->lastUpdate.volA = 0;
    }

    il = 32767.0f * vi.volAuxBL;
    ir = 32767.0f * vi.volAuxBR;
    is = 32767.0f * vi.volAuxBS;
    if (dsp_vptr->lastUpdate.volB == 0xFF || dsp_vptr->volLb != il || dsp_vptr->volRb != ir ||
        dsp_vptr->volSb != is) {
        dsp_vptr->volLb = il;
        dsp_vptr->volRb = ir;
        dsp_vptr->volSb = is;
        dsp_vptr->changed[0] |= 4;
        dsp_vptr->lastUpdate.volB = 0;
    }

    if (HwGetITDMode(dsp_vptr)) {
        SetupITD(dsp_vptr, pan >> 16);
    }
}

void HwOff(u32 v) {
    SalDeactivateVoice(&DspVoice[v]);
}

void HwSetAuxProcessingCallbacks(u8 studio, SND_AUX_CALLBACK auxA, void* userA, SND_AUX_CALLBACK auxB, void* userB) {
    DspStudio[studio].auxAHandler = auxA;
    DspStudio[studio].auxAUser = userA;
    DspStudio[studio].auxBHandler = auxB;
    DspStudio[studio].auxBUser = userB;
}

void HwActivateStudio(u8 studio, u32 isMaster, u32 type) {
    SalActivateStudio(studio, isMaster, type);
}

void HwDeactivateStudio(u8 studio) {
    SalDeactivateStudio(studio);
}

u32 HwAddInput(u8 studio, SND_STUDIO_INPUT* in_desc) {
    return SalAddStudioInput(&DspStudio[studio], in_desc);
}

u32 HwRemoveInput(u8 studio, SND_STUDIO_INPUT* in_desc) {
    return SalRemoveStudioInput(&DspStudio[studio], in_desc);
}

u32 HwGetPos(u32 v) {
    u32 pos;
    u32 off;

    if (DspVoice[v].state != 2) {
        return 0;
    }

    switch (DspVoice[v].smp_info.compType) {
    case 0:
    case 1:
    case 4:
    case 5:
        pos = ((DspVoice[v].currentAddr - (u32)DspVoice[v].smp_info.addr * 2) / 16) * 14;
        off = DspVoice[v].currentAddr & 0xF;
        if (off >= 2) {
            pos += off - 2;
        }
        break;
    case 3:
        pos = DspVoice[v].currentAddr - (u32)DspVoice[v].smp_info.addr;
        break;
    case 2:
        pos = DspVoice[v].currentAddr - ((u32)DspVoice[v].smp_info.addr / 2);
        break;
    }

    return pos;
}

void HwFlushStream(void* base, u32 offset, u32 bytes, u8 hwStreamHandle) {
    u32 aram;
    u32 mram;
    u32 len;

    aram = AramGetStreamBufferAddress(hwStreamHandle, &len);
    bytes += offset & 31;
    offset &= ~31;
    bytes = (bytes + 31) & ~31;
    mram = (u32)base + offset;
    DCStoreRange((void*)mram, bytes);
    AramUploadData((void*)mram, aram + offset, bytes, 1);
}

u8 HwInitStream(u32 len) {
    return AramAllocateStreamBuffer(len);
}

void HwExitStream(u8 id) {
    AramFreeStreamBuffer(id);
}

void* HwGetStreamPlayBuffer(u8 hwStreamHandle) {
    return (void*)AramGetStreamBufferAddress(hwStreamHandle, NULL);
}

void* HwTransAddr(void* samples) {
    return samples;
}

u32 HwFrq2Pitch(u32 frq) {
    return (frq * 4096.0f) / SynthInfo.mixFrq;
}

void HwInitSampleMem(u32 baseAddr, u32 length) {
    MUSY_ASSERT(baseAddr == 0x00000000);
    AramInit(length);
}

void HwExitSampleMem(void) {
    AramExit();
}

static u32 convert_length(u32 len, u8 type) {
    switch (type) {
    case 0:
    case 1:
    case 4:
    case 5:
        len = ((len + 13) / 14) * 8;
        break;
    case 2:
        len *= 2;
        break;
    }
    return len;
}

void HwSaveSample(void* header, void* data) {
    u32 len = ((u32*)*(u32*)header)[1] & 0xFFFFFF;
    u8 type = ((u32*)*(u32*)header)[1] >> 24;

    len = convert_length(len, type);
    *(u32*)data = (u32)AramStoreData((void*)*(u32*)data, len);
}

void HwRemoveSample(void* header, void* data) {
    u32 len = ((u32*)header)[1] & 0xFFFFFF;
    u8 type = ((u32*)header)[1] >> 24;

    len = convert_length(len, type);
    AramRemoveData(data, len);
}

void HwSyncSampleMem(void) {
    AramSyncTransferQueue();
}

void HwFrameDone(void) {
}

void SndSetHooks(SND_HOOKS* hooks) {
    salHooks = *hooks;
}

void HwDisableHRTF(void) {
    DspHRTFOn = FALSE;
}

#ifdef __cplusplus
}
#endif
