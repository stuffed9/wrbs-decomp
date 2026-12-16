#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

// Older than the 2.0 hardware.c: no salMaxStudioNum, no virtual samples and no profiling.

u8 salTimeOffset;
SND_HOOKS salHooks;
u8 salNumVoices;
u8 salAuxFrame;
u8 salFrame;

static volatile const u16 itdOffTab[128] = {
    0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  1,  1,  1,  1,  1,  1,  1,  2,  2,  2,  2,
    2,  3,  3,  3,  3,  3,  4,  4,  4,  4,  5,  5,  5,  6,  6,  6,  7,  7,  7,  8,  8,  8,
    9,  9,  9,  10, 10, 10, 11, 11, 12, 12, 12, 13, 13, 13, 14, 14, 15, 15, 15, 16, 16, 17,
    17, 17, 18, 18, 19, 19, 19, 20, 20, 20, 21, 21, 22, 22, 22, 23, 23, 23, 24, 24, 24, 25,
    25, 25, 26, 26, 26, 27, 27, 27, 28, 28, 28, 28, 29, 29, 29, 29, 29, 30, 30, 30, 30, 30,
    31, 31, 31, 31, 31, 31, 31, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32,
};

void streamCorrectLoops(void);
void seqHandle(u32 deltaTime);
void synthHandle(u32 deltaTime);
void s3dHandle(void);
void streamHandle(void);
void DCStoreRange(void* addr, u32 nBytes);

void hwSetTimeOffset(u8 offset);
void hwSetSRCType(u32 v, u8 salSRCType);
void hwSetPolyPhaseFilter(u32 v, u8 salCoefSel);
void hwSetITDMode(u32 v, u8 mode);

void snd_handle_irq(void) {
    u8 r;
    u8 i;
    u8 v;

    if (sndActive == 0) {
        return;
    }

    streamCorrectLoops();
    hwIRQEnterCritical();
    salCtrlDsp((u16*)salAiGetDest());
    hwIRQLeaveCritical();
    hwIRQEnterCritical();
    salHandleAuxProcessing();
    hwIRQLeaveCritical();
    hwIRQEnterCritical();
    salFrame ^= 1;
    salAuxFrame = (salAuxFrame + 1) % 3;

    for (v = 0; v < salNumVoices; ++v) {
        for (i = 0; i < 5; ++i) {
            dspVoice[v].changed[i] = 0;
        }
    }

    hwIRQLeaveCritical();
    for (r = 0; r < 5; ++r) {
        hwIRQEnterCritical();
        hwSetTimeOffset(r);
        seqHandle(256);
        synthHandle(256);
        hwIRQLeaveCritical();
    }

    hwIRQEnterCritical();
    s3dHandle();
    hwIRQLeaveCritical();
    hwIRQEnterCritical();
    streamHandle();
    hwIRQLeaveCritical();
}

s32 hwInit(u32* frq, u16 numVoices, u32 flags) {
    MUSY_DEBUG("Entering hwInit()\n\n");
    hwInitIrq();
    salFrame = 0;
    salAuxFrame = 0;
    salMessageCallback = NULL;
    if (salInitAi(snd_handle_irq, flags, frq) != 0) {
        MUSY_DEBUG("salInitAi() is done.\n\n");
        if (salInitDspCtrl(numVoices, (flags & 1) != 0) != 0) {
            MUSY_DEBUG("salInitDspCtrl() is done.\n\n");
            if (salInitDsp(flags) != 0) {
                MUSY_DEBUG("salInitDsp() is done.\n\n");
                hwEnableIrq();
                MUSY_DEBUG("Starting AI DMA...\n\n");
                salStartAi();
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

void hwExit(void) {
    hwDisableIrq();
    salExitDsp();
    salExitDspCtrl();
    salExitAi();
    hwEnableIrq();
    hwExitIrq();
}

void hwSetTimeOffset(u8 offset) {
    salTimeOffset = offset;
}

u8 hwGetTimeOffset(void) {
    return salTimeOffset;
}

u32 hwIsActive(u32 v) {
    return dspVoice[v].state != 0;
}

u32 hwGlobalActivity(void) {
    return FALSE;
}

void hwSetMesgCallback(void (*callback)(u32 mesg, u32 voiceID)) {
    salMessageCallback = callback;
}

void hwSetPriority(u32 v, u32 prio) {
    dspVoice[v].prio = prio;
}

void hwInitSamplePlayback(u32 v, u16 smpID, void* newsmp, u32 set_defadsr, u32 prio, u32 callbackUserValue,
                          u32 setSRC, u8 itdMode) {
    u8 i;
    u32 bf;

    bf = 0;
    for (i = 0; i <= salTimeOffset; ++i) {
        bf |= dspVoice[v].changed[i] & 0x20;
        dspVoice[v].changed[i] = 0;
    }

    dspVoice[v].changed[0] = bf;
    dspVoice[v].prio = prio;
    dspVoice[v].mesgCallBackUserValue = callbackUserValue;
    dspVoice[v].flags = 0;
    dspVoice[v].smp_id = smpID;
    dspVoice[v].smp_info = *(SAMPLE_INFO*)newsmp;

    if (set_defadsr != 0) {
        dspVoice[v].adsr.mode = 0;
        dspVoice[v].adsr.data.dls.aTime = 0;
        dspVoice[v].adsr.data.dls.dTime = 0;
        dspVoice[v].adsr.data.dls.sLevel = 0x7FFF;
        dspVoice[v].adsr.data.dls.rTime = 0;
    }

    dspVoice[v].lastUpdate.pitch = 0xFF;
    dspVoice[v].lastUpdate.vol = 0xFF;
    dspVoice[v].lastUpdate.volA = 0xFF;
    dspVoice[v].lastUpdate.volB = 0xFF;

    if (setSRC != 0) {
        hwSetSRCType(v, 0);
        hwSetPolyPhaseFilter(v, 1);
    }

    hwSetITDMode(v, itdMode);
}

void hwRelease(u32 v) {
    switch (dspVoice[v].adsr.mode) {
    case 0:
        dspVoice[v].adsr.data.linear.rTime = 10;
        dspVoice[v].changed[salTimeOffset] |= 0x40;
        break;
    case 1:
        dspVoice[v].adsr.data.dls.rTime = 10;
        dspVoice[v].changed[salTimeOffset] |= 0x40;
        break;
    }
}

void hwBreak(u32 v) {
    dspVoice[v].changed[salTimeOffset] |= 0x20;
}

void hwSetADSR(u32 v, void* _adsr, u8 mode) {
    u32 sl;
    ADSR_INFO* adsr = (ADSR_INFO*)_adsr;

    switch (mode) {
    case 0:
        dspVoice[v].adsr.mode = 0;
        dspVoice[v].adsr.data.linear.aTime = adsr->data.linear.atime;
        dspVoice[v].adsr.data.linear.dTime = adsr->data.linear.dtime;
        if ((sl = adsr->data.linear.slevel << 3) > 0x7FFF) {
            sl = 0x7FFF;
        }
        dspVoice[v].adsr.data.linear.sLevel = sl;
        dspVoice[v].adsr.data.linear.rTime = adsr->data.linear.rtime;
        break;
    case 1:
    case 2:
        dspVoice[v].adsr.mode = 1;
        dspVoice[v].adsr.data.dls.aMode = 0;
        if (mode == 1) {
            dspVoice[v].adsr.data.dls.aTime = adsrConvertTimeCents(adsr->data.dls.atime) & 0xFFFF;
            dspVoice[v].adsr.data.dls.dTime = adsrConvertTimeCents(adsr->data.dls.dtime) & 0xFFFF;
            sl = adsr->data.dls.slevel >> 2;
            if (sl > 0x3FF) {
                sl = 0x3FF;
            }
            dspVoice[v].adsr.data.dls.sLevel = 193 - dspScale2IndexTab[sl];
        } else {
            dspVoice[v].adsr.data.dls.aTime = adsr->data.dls.atime & 0xFFFF;
            dspVoice[v].adsr.data.dls.dTime = adsr->data.dls.dtime & 0xFFFF;
            dspVoice[v].adsr.data.dls.sLevel = adsr->data.dls.slevel;
        }
        dspVoice[v].adsr.data.dls.rTime = adsr->data.dls.rtime;
        break;
    }

    dspVoice[v].changed[0] |= 0x10;
}

void hwSetStreamLoopPS(u32 v, u8 ps) {
    dspVoice[v].streamLoopPS = ps;
}

void hwStart(u32 v, u8 studio) {
    dspVoice[v].singleOffset = salTimeOffset;
    salActivateVoice(&dspVoice[v], studio);
}

void hwKeyOff(u32 v) {
    dspVoice[v].changed[salTimeOffset] |= 0x40;
}

void hwSetPitch(u32 v, u16 speed) {
    DSPvoice* dsp_vptr = &dspVoice[v];

    if (speed >= 0x4000) {
        speed = 0x3FFF;
    }

    if (dsp_vptr->lastUpdate.pitch != 0xFF && dsp_vptr->pitch[dsp_vptr->lastUpdate.pitch] == speed * 16) {
        return;
    }

    dsp_vptr->pitch[salTimeOffset] = speed * 16;
    dsp_vptr->changed[salTimeOffset] |= 8;
    dsp_vptr->lastUpdate.pitch = salTimeOffset;
}

void hwSetSRCType(u32 v, u8 salSRCType) {
    static u16 dspSRCType[3] = { 0, 1, 2 };
    DSPvoice* dsp_vptr = &dspVoice[v];

    dsp_vptr->srcTypeSelect = dspSRCType[salSRCType];
    dsp_vptr->changed[0] |= 0x100;
}

void hwSetPolyPhaseFilter(u32 v, u8 salCoefSel) {
    static u16 dspCoefSel[3] = { 0, 1, 2 };
    DSPvoice* dsp_vptr = &dspVoice[v];

    dsp_vptr->srcCoefSelect = dspCoefSel[salCoefSel];
    dsp_vptr->changed[0] |= 0x80;
}

static void SetupITD(DSPvoice* dsp_vptr, u8 pan) {
    dsp_vptr->itdShiftL = itdOffTab[pan];
    dsp_vptr->itdShiftR = 32 - itdOffTab[pan];
    dsp_vptr->changed[0] |= 0x200;
}

void hwSetITDMode(u32 v, u8 mode) {
    if (!mode) {
        dspVoice[v].flags |= 0x80000000;
        dspVoice[v].itdShiftL = 16;
        dspVoice[v].itdShiftR = 16;
        return;
    }
    dspVoice[v].flags &= ~0x80000000;
}

#define HwGetITDMode(dsp_vptr) ((dsp_vptr)->flags & 0x80000000)

void hwSetVolume(u32 v, u8 table, f32 vol, u32 pan, u32 span, f32 auxa, f32 auxb) {
    SAL_VOLINFO vi;
    u16 il;
    u16 ir;
    u16 is;
    DSPvoice* dsp_vptr = &dspVoice[v];

    if (vol >= 1.0f) {
        vol = 1.0f;
    }
    if (auxa >= 1.0f) {
        auxa = 1.0f;
    }
    if (auxb >= 1.0f) {
        auxb = 1.0f;
    }

    salCalcVolume(table, &vi, vol, pan, span, auxa, auxb, HwGetITDMode(dsp_vptr) != 0,
                  dspStudio[dsp_vptr->studio].type == 1);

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

void hwOff(u32 v) {
    salDeactivateVoice(&dspVoice[v]);
}

void hwSetAUXProcessingCallbacks(u8 studio, SND_AUX_CALLBACK auxA, void* userA, SND_AUX_CALLBACK auxB, void* userB) {
    dspStudio[studio].auxAHandler = auxA;
    dspStudio[studio].auxAUser = userA;
    dspStudio[studio].auxBHandler = auxB;
    dspStudio[studio].auxBUser = userB;
}

void hwActivateStudio(u8 studio, u32 isMaster, u32 type) {
    salActivateStudio(studio, isMaster, type);
}

void hwDeactivateStudio(u8 studio) {
    salDeactivateStudio(studio);
}

u32 hwAddInput(u8 studio, SND_STUDIO_INPUT* in_desc) {
    return salAddStudioInput(&dspStudio[studio], in_desc);
}

u32 hwRemoveInput(u8 studio, SND_STUDIO_INPUT* in_desc) {
    return salRemoveStudioInput(&dspStudio[studio], in_desc);
}

u32 hwGetPos(u32 v) {
    u32 pos;
    u32 off;

    if (dspVoice[v].state != 2) {
        return 0;
    }

    switch (dspVoice[v].smp_info.compType) {
    case 0:
    case 1:
    case 4:
    case 5:
        pos = ((dspVoice[v].currentAddr - (u32)dspVoice[v].smp_info.addr * 2) / 16) * 14;
        off = dspVoice[v].currentAddr & 0xF;
        if (off >= 2) {
            pos += off - 2;
        }
        break;
    case 3:
        pos = dspVoice[v].currentAddr - (u32)dspVoice[v].smp_info.addr;
        break;
    case 2:
        pos = dspVoice[v].currentAddr - ((u32)dspVoice[v].smp_info.addr / 2);
        break;
    }

    return pos;
}

void hwFlushStream(void* base, u32 offset, u32 bytes, u8 hwStreamHandle) {
    u32 aram;
    u32 mram;
    u32 len;

    aram = aramGetStreamBufferAddress(hwStreamHandle, &len);
    bytes += offset & 31;
    offset &= ~31;
    bytes = (bytes + 31) & ~31;
    mram = (u32)base + offset;
    DCStoreRange((void*)mram, bytes);
    aramUploadData((void*)mram, aram + offset, bytes, 1);
}

u8 hwInitStream(u32 len) {
    return aramAllocateStreamBuffer(len);
}

void hwExitStream(u8 id) {
    aramFreeStreamBuffer(id);
}

void* hwGetStreamPlayBuffer(u8 hwStreamHandle) {
    return (void*)aramGetStreamBufferAddress(hwStreamHandle, NULL);
}

void* hwTransAddr(void* samples) {
    return samples;
}

u32 hwFrq2Pitch(u32 frq) {
    return (frq * 4096.0f) / synthInfo.mixFrq;
}

void hwInitSampleMem(u32 baseAddr, u32 length) {
    MUSY_ASSERT(baseAddr == 0x00000000);
    aramInit(length);
}

void hwExitSampleMem(void) {
    aramExit();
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

void hwSaveSample(void* header, void* data) {
    u32 len = ((u32*)*(u32*)header)[1] & 0xFFFFFF;
    u8 type = ((u32*)*(u32*)header)[1] >> 24;

    len = convert_length(len, type);
    *(u32*)data = (u32)aramStoreData((void*)*(u32*)data, len);
}

void hwRemoveSample(void* header, void* data) {
    u32 len = ((u32*)header)[1] & 0xFFFFFF;
    u8 type = ((u32*)header)[1] >> 24;

    len = convert_length(len, type);
    aramRemoveData(data, len);
}

void hwSyncSampleMem(void) {
    aramSyncTransferQueue();
}

void hwFrameDone(void) {
}

void sndSetHooks(SND_HOOKS* hooks) {
    salHooks = *hooks;
}

void hwDisableHRTF(void) {
    dspHRTFOn = FALSE;
}

#ifdef __cplusplus
}
#endif
