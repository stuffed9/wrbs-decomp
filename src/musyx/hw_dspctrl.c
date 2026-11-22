#include <musyx_internal.h>
#include <string.h>
#include <dolphin/os.h>

#ifdef __cplusplus
extern "C" {
#endif

// MusyX DSP controller: voices and studios, and the DSP command list built every audio frame.
// Follows the AxioDL MusyX hw_dspctrl.c (via refs/pkmn-colosseum), but this version is older:
// eight studios, no virtual samples, no ramp-reset patches and the volume deltas are set up inline.

typedef struct DSPADPCMblock {
    s16 Y0;
    s16 Y1;
    u8 PS;
    u8 reserved;
} DSPADPCMblock;

typedef struct DSPADPCMplusInfo {
    u16 numCoef;
    u8 initialPS;
    u8 loopPS;
    s16 loopY0;
    s16 loopY1;
    s16 coefTab[8][2];
    DSPADPCMblock blk[1];
} DSPADPCMplusInfo;

typedef struct SNDADPCMinfo {
    u16 numCoef;
    u8 initialPS;
    u8 loopPS;
    s16 loopY0;
    s16 loopY1;
    s16 coefTab[8][2];
} SNDADPCMinfo;

typedef struct _SPB {
    u16 dpopLHi, dpopLLo, dpopLDelta;
    u16 dpopRHi, dpopRLo, dpopRDelta;
    u16 dpopSHi, dpopSLo, dpopSDelta;
    u16 dpopALHi, dpopALLo, dpopALDelta;
    u16 dpopARHi, dpopARLo, dpopARDelta;
    u16 dpopASHi, dpopASLo, dpopASDelta;
    u16 dpopBLHi, dpopBLLo, dpopBLDelta;
    u16 dpopBRHi, dpopBRLo, dpopBRDelta;
    u16 dpopBSHi, dpopBSLo, dpopBSDelta;
} _SPB;

void DCFlushRange(void* addr, u32 size);
void DCInvalidateRange(void* addr, u32 size);
void DCStoreRangeNoSync(void* addr, u32 size);
void DCFlushRangeNoSync(void* addr, u32 size);
u32 AramGetZeroBuffer(void);

void SalActivateStudio(u8 studio, u32 isMaster, u32 type);
void SalInitHRTFBuffer(void);
void SalSynthSendMessage(DSPvoice* voice, u32 message);

// DSP cycles of a mixer configuration, indexed by mixerCtrl.
static u16 MixerCycles[16] = {
    1470, 2940, 2940, 4410, 2230, 4460, 4460, 6690, 2470, 4940, 4940, 7410, 3735, 7470, 7470, 11205,
};

// DSP cycles of the sample rate converter, indexed by the pitch ratio and the SRC type.
static u16 SRCCycles[3][3] = {
    {2990, 2990, 1115},
    {3300, 3300, 1115},
    {3700, 3700, 1115},
};

DSPstudioinfo DspStudio[8];

u32 DspARAMZeroBuffer = 0;
u16* DspCmdLastLoad = NULL;
u16* DspCmdLastBase = NULL;
u16 DspCmdLastSize = 0;
u16* DspCmdCurBase = NULL;
u16* DspCmdMaxPtr = NULL;
u16* DspCmdPtr = NULL;
u16 DspCmdFirstSize = 0;
u16* DspCmdList = NULL;
u32 DspHRTFOn = FALSE;
u8* DspHrtfHistoryBuffer = NULL;
u16* DspSurround = NULL;
void* DspITDBuffer = NULL;
DSPvoice* DspVoice = NULL;
void (*SalMessageCallback)(u32 mesg, u32 voiceID) = NULL;

u32 SalInitDspCtrl(u8 numVoices, u32 defaultStudioDPL2) {
    u32 i;
    u32 j;
    u32 itdPtr;

    SalNumVoices = numVoices;

    DspARAMZeroBuffer = AramGetZeroBuffer();
    if ((DspCmdList = (u16*)salMalloc(1024 * sizeof(u16)))) {
        MUSY_DEBUG("Allocated dspCmdList.\n\n");
        if ((DspSurround = (u16*)salMalloc(160 * sizeof(s32)))) {
            MUSY_DEBUG("Allocated surround buffer.\n\n");
            memset(DspSurround, 0, 160 * sizeof(s32));
            DCFlushRange(DspSurround, 160 * sizeof(s32));
            if ((DspVoice = (DSPvoice*)salMalloc(SalNumVoices * sizeof(DSPvoice)))) {
                MUSY_DEBUG("Allocated HW voice array.\n\n");
                if ((DspITDBuffer = salMalloc(SalNumVoices * 64))) {
                    MUSY_DEBUG("Allocated ITD buffers for voice array.\n\n");
                    DCInvalidateRange(DspITDBuffer, SalNumVoices * 64);
                    itdPtr = (u32)DspITDBuffer;
                    for (i = 0; i < SalNumVoices; ++i) {
                        MUSY_DEBUG("Initializing voice %d...\n", i);
                        DspVoice[i].state = 0;
                        DspVoice[i].postBreak = 0;
                        DspVoice[i].lastUpdate.pitch = 0xFF;
                        DspVoice[i].lastUpdate.vol = 0xFF;
                        DspVoice[i].lastUpdate.volA = 0xFF;
                        DspVoice[i].lastUpdate.volB = 0xFF;
                        DspVoice[i].pb = (_PB*)salMalloc(sizeof(_PB));
                        memset(DspVoice[i].pb, 0, sizeof(_PB));
                        DspVoice[i].patchData = salMalloc(0x80);
                        DspVoice[i].pb->currHi = ((u32)DspVoice[i].pb >> 16);
                        DspVoice[i].pb->currLo = (u16)(u32)DspVoice[i].pb;
                        DspVoice[i].pb->update.dataHi = ((u32)DspVoice[i].patchData >> 16);
                        DspVoice[i].pb->update.dataLo = ((u16)(u32)DspVoice[i].patchData);
                        DspVoice[i].pb->itd.bufferHi = ((u32)itdPtr >> 16);
                        DspVoice[i].pb->itd.bufferLo = ((u16)itdPtr);
                        DspVoice[i].itdBuffer = (void*)itdPtr;
                        itdPtr += 0x40;
                        DCStoreRangeNoSync(DspVoice[i].pb, sizeof(_PB));
                        for (j = 0; j < 5; ++j) {
                            DspVoice[i].changed[j] = 0;
                        }
                    }

                    MUSY_DEBUG("All voices initialized.\n\n");

                    for (i = 0; i < 8; ++i) {
                        MUSY_DEBUG("Initializing studio %d...\n", i);
                        DspStudio[i].state = 0;
                        if (!(DspStudio[i].spb = salMalloc(0x36 /* sizeof(_SPB) */))) {
                            return FALSE;
                        }

                        if (!(DspStudio[i].main[0] = (s32*)salMalloc(0x3C00))) {
                            return FALSE;
                        }

                        memset(DspStudio[i].main[0], 0, 0x3C00);
                        DCFlushRangeNoSync(DspStudio[i].main[0], 0x3C00);
                        DspStudio[i].main[1] = DspStudio[i].main[0] + 0x1E0;
                        DspStudio[i].auxA[0] = DspStudio[i].main[1] + 0x1E0;
                        DspStudio[i].auxA[1] = DspStudio[i].auxA[0] + 0x1E0;
                        DspStudio[i].auxA[2] = DspStudio[i].auxA[1] + 0x1E0;
                        DspStudio[i].auxB[0] = DspStudio[i].auxA[2] + 0x1E0;
                        DspStudio[i].auxB[1] = DspStudio[i].auxB[0] + 0x1E0;
                        DspStudio[i].auxB[2] = DspStudio[i].auxB[1] + 0x1E0;
                        memset(DspStudio[i].spb, 0, 0x36 /* sizeof(_SPB) */);
                        DspStudio[i].hostDPopSum.l = DspStudio[i].hostDPopSum.r = DspStudio[i].hostDPopSum.s = 0;
                        DspStudio[i].hostDPopSum.lA = DspStudio[i].hostDPopSum.rA = DspStudio[i].hostDPopSum.sA = 0;
                        DspStudio[i].hostDPopSum.lB = DspStudio[i].hostDPopSum.rB = DspStudio[i].hostDPopSum.sB = 0;
                        DCFlushRangeNoSync(DspStudio[i].spb, 0x36);
                    }
                    MUSY_DEBUG("All studios are initialized.\n\n");
                    SalActivateStudio(0, 1, defaultStudioDPL2 != FALSE ? 1 : 0);
                    MUSY_DEBUG("Default studio is active.\n\n");
                    if (!(DspHrtfHistoryBuffer = (u8*)salMalloc(0x100))) {
                        return FALSE;
                    }

                    SalInitHRTFBuffer();
                    return TRUE;
                }
            }
        }
    }

    return FALSE;
}

void SalInitHRTFBuffer(void) {
    memset(DspHrtfHistoryBuffer, 0, 0x100);
    DCFlushRangeNoSync(DspHrtfHistoryBuffer, 0x100);
}

u32 SalExitDspCtrl(void) {
    u8 i;

    salFree(DspHrtfHistoryBuffer);
    for (i = 0; i < SalNumVoices; i++) {
        salFree(DspVoice[i].pb);
        salFree(DspVoice[i].patchData);
    }
    for (i = 0; i < 8; i++) {
        salFree(DspStudio[i].spb);
        salFree(DspStudio[i].main[0]);
    }
    salFree(DspITDBuffer);
    salFree(DspVoice);
    salFree(DspSurround);
    salFree(DspCmdList);
    return 1;
}

void SalActivateStudio(u8 studio, u32 isMaster, u32 type) {
    memset(DspStudio[studio].main[0], 0, 0x3C00);
    DCFlushRangeNoSync(DspStudio[studio].main[0], 0x3C00);
    memset(DspStudio[studio].spb, 0, 0x36 /* sizeof(_SPB) */);
    DspStudio[studio].hostDPopSum.l = DspStudio[studio].hostDPopSum.r = DspStudio[studio].hostDPopSum.s = 0;
    DspStudio[studio].hostDPopSum.lA = DspStudio[studio].hostDPopSum.rA = DspStudio[studio].hostDPopSum.sA = 0;
    DspStudio[studio].hostDPopSum.lB = DspStudio[studio].hostDPopSum.rB = DspStudio[studio].hostDPopSum.sB = 0;
    DCFlushRangeNoSync(DspStudio[studio].spb, 0x36 /* sizeof(_SPB) */);
    memset(DspStudio[studio].auxA[0], 0, 0x780);
    DCFlushRangeNoSync(DspStudio[studio].auxA[0], 0x780);
    memset(DspStudio[studio].auxB[0], 0, 0x780);
    DCFlushRangeNoSync(DspStudio[studio].auxB[0], 0x780);
    DspStudio[studio].voiceRoot = NULL;
    DspStudio[studio].alienVoiceRoot = NULL;
    DspStudio[studio].state = 1;
    DspStudio[studio].isMaster = isMaster;
    DspStudio[studio].numInputs = 0;
    DspStudio[studio].type = type;
    DspStudio[studio].auxAHandler = DspStudio[studio].auxBHandler = NULL;
}

void SalDeactivateStudio(u8 studio) {
    DspStudio[studio].state = 0;
}

static void AddDpop(s32* sum, s16 delta) {
    *sum += delta;
    *sum = (*sum > 0x7FFFFF) ? 0x7FFFFF : (*sum < -0x7FFFFF ? -0x7FFFFF : *sum);
}

static void HandleDepopVoice(DSPstudioinfo* stp, DSPvoice* dsp_vptr) {
    _PB* pb;

    dsp_vptr->postBreak = 0;
    dsp_vptr->pb->state = 0;
    pb = dsp_vptr->pb;

    AddDpop(&stp->hostDPopSum.l, (s16)pb->dpop.aL);
    AddDpop(&stp->hostDPopSum.r, (s16)pb->dpop.aR);

    if ((pb->mixerCtrl & 0x04) != 0) {
        AddDpop(&stp->hostDPopSum.s, (s16)pb->dpop.aS);
    }

    if ((pb->mixerCtrl & 0x01) != 0) {
        AddDpop(&stp->hostDPopSum.lA, (s16)pb->dpop.aAuxAL);
        AddDpop(&stp->hostDPopSum.rA, (s16)pb->dpop.aAuxAR);

        if ((pb->mixerCtrl & 0x04) != 0 || stp->type == 1) {
            AddDpop(&stp->hostDPopSum.sA, (s16)pb->dpop.aAuxAS);
        }
    }

    if (stp->type == 0) {
        if ((pb->mixerCtrl & 0x02) != 0) {
            AddDpop(&stp->hostDPopSum.lB, (s16)pb->dpop.aAuxBL);
            AddDpop(&stp->hostDPopSum.rB, (s16)pb->dpop.aAuxBR);

            if ((pb->mixerCtrl & 0x04) != 0) {
                AddDpop(&stp->hostDPopSum.sB, (s16)pb->dpop.aAuxBS);
            }
        }
    } else {
        AddDpop(&stp->hostDPopSum.lB, (s16)pb->dpop.aAuxBL);
        AddDpop(&stp->hostDPopSum.rB, (s16)pb->dpop.aAuxBR);
    }
}

static void SortVoices(DSPvoice** voices, s32 l, s32 r) {
    s32 i;
    s32 last;
    DSPvoice* tmp;

    if (l >= r) {
        return;
    }

    tmp = voices[l];
    voices[l] = voices[(l + r) / 2];
    voices[(l + r) / 2] = tmp;
    last = l;
    i = l + 1;

    for (; i <= r; ++i) {
        if (voices[i]->prio < voices[l]->prio) {
            last += 1;
            tmp = voices[last];
            voices[last] = voices[i];
            voices[i] = tmp;
        }
    }

    tmp = voices[l];
    voices[l] = voices[last];
    voices[last] = tmp;
    SortVoices(voices, l, last - 1);
    SortVoices(voices, last + 1, r);
}

static void sal_setup_dspvol(u16* dsp_delta, u16* last_vol, u16 vol) {
    *dsp_delta = ((s16)vol - (s16)*last_vol) / 160;
    *last_vol += (s16)*dsp_delta * 160;
}

static void sal_update_hostplayinfo(DSPvoice* dsp_vptr) {
    u32 old_lo;
    u32 pitch;

    if (dsp_vptr->smp_info.loopLength != 0) {
        return;
    }
    if (dsp_vptr->pb->srcSelect != 2) {
        pitch = dsp_vptr->playInfo.pitch << 5;
    } else {
        pitch = 0x200000;
    }
    old_lo = dsp_vptr->playInfo.posLo;
    dsp_vptr->playInfo.posLo += pitch << 16;
    if (old_lo > dsp_vptr->playInfo.posLo) {
        dsp_vptr->playInfo.posHi += (pitch >> 16) + 1;
    } else {
        dsp_vptr->playInfo.posHi += pitch >> 16;
    }
}

static void DoDepopFade(s32* dspStart, s16* dspDelta, s32* hostSum) {
    if (*hostSum <= -160) {
        *dspDelta = (*hostSum <= -3200) ? 20 : (s16)(-*hostSum / 160);
    } else if (*hostSum >= 160) {
        *dspDelta = (*hostSum >= 3200) ? -20 : (s16)(-*hostSum / 160);
    } else {
        *dspDelta = 0;
    }
    *dspStart = *hostSum;
    *hostSum += *dspDelta * 160;
}

// Makes room for n more u16s in the command list, chaining onto the next buffer when it is full.
#define DSP_CMD_ENSURE(n)                                                       \
    if ((DspCmdPtr + (n)) > (DspCmdMaxPtr - 4)) {                               \
        u16 size;                                                               \
        DspCmdPtr[0] = 13;                                                      \
        DspCmdPtr[1] = (u32)DspCmdMaxPtr >> 16;                                 \
        DspCmdPtr[2] = (u32)DspCmdMaxPtr;                                       \
        size = (((u32)(DspCmdPtr + 4) - (u32)DspCmdCurBase) + 3) & 0xFFFC;      \
        if (DspCmdLastLoad) {                                                   \
            DspCmdLastLoad[3] = size;                                           \
            DCStoreRangeNoSync(DspCmdLastBase, DspCmdLastSize);                 \
        } else {                                                                \
            DspCmdFirstSize = size;                                             \
        }                                                                       \
        DspCmdLastLoad = DspCmdPtr;                                             \
        DspCmdLastSize = size;                                                  \
        DspCmdLastBase = DspCmdCurBase;                                         \
        DspCmdCurBase = DspCmdPtr = DspCmdMaxPtr;                               \
        DspCmdMaxPtr = DspCmdPtr + 0xC0;                                        \
    }

void SalBuildCommandList(u16* dest, u32 nsDelay) {
    static DSPvoice* voices[64];
    u8 s;
    u8 mix_start;
    u8 st;
    u8 st1;
    u8 getAuxFrame;
    DSPvoice* dsp_vptr;
    DSPvoice* next_dsp_vptr;
    u32 tmp_addr;
    u32 addr;
    u32 base;
    u32 in;
    u32 voiceNum;
    u32 cyclesUsed;
    u16* pptr;
    u16* pend;
    u16 adsr_start;
    u16 adsr_delta;
    u16 old_adsr_delta;
    s32 current_delta;
    s32 v;
    _PB* pb;
    _PB* last_pb;
    u32 VoiceDone;
    u32 needsDelta;
    u32 newVoice;
    _SPB* spb;
    DSPstudioinfo* stp;
    u32 procVoiceFlag;

    DspCmdCurBase = DspCmdPtr = DspCmdList;
    DspCmdMaxPtr = DspCmdPtr + 0xC0;
    DspCmdLastLoad = NULL;
    if (nsDelay < 200) {
        cyclesUsed = 10430;
    } else {
        cyclesUsed = ((nsDelay - 200) * ((__OSBusClock / 400) / 5000)) + 10430;
    }
    if (DspHRTFOn != FALSE) {
        cyclesUsed += 45000;
    }
    for (st = 0; st < 8; st++) {
        if (DspStudio[st].state == 1) {
            stp = &DspStudio[st];
            for (dsp_vptr = stp->voiceRoot; dsp_vptr; dsp_vptr = next_dsp_vptr) {
                next_dsp_vptr = dsp_vptr->next;
                if ((dsp_vptr->postBreak != 0) || ((dsp_vptr->changed[0] & 0x20) != 0)) {
                    HandleDepopVoice(stp, dsp_vptr);
                    if (dsp_vptr->state != 1) {
                        SalDeactivateVoice(dsp_vptr);
                    }
                }
            }
            dsp_vptr = stp->alienVoiceRoot;
            while (dsp_vptr) {
                HandleDepopVoice(stp, dsp_vptr);
                dsp_vptr = dsp_vptr->nextAlien;
            }
            stp->alienVoiceRoot = NULL;

            DSP_CMD_ENSURE(3)

            DspCmdPtr[0] = 0;
            DspCmdPtr[1] = (u32)stp->spb >> 16;
            DspCmdPtr[2] = (u32)stp->spb;
            DspCmdPtr += 3;
            cyclesUsed += 0x2C62;
            for (in = 0; in < stp->numInputs; in++) {
                DSP_CMD_ENSURE(6)

                DspCmdPtr[0] = 1;
                DspCmdPtr[1] = (u32)DspStudio[stp->in[in].studio].main[SalFrame ^ 1] >> 16;
                DspCmdPtr[2] = (u32)DspStudio[stp->in[in].studio].main[SalFrame ^ 1];
                DspCmdPtr[3] = stp->in[in].vol;
                DspCmdPtr[4] = stp->in[in].volA;
                DspCmdPtr[5] = stp->in[in].volB;
                DspCmdPtr += 6;
                cyclesUsed += 0x294D;
            }
            last_pb = NULL;
            for (v = 0, dsp_vptr = stp->voiceRoot; dsp_vptr; v++, dsp_vptr = dsp_vptr->next) {
                voices[v] = dsp_vptr;
            }
            voiceNum = v;
            SortVoices(voices, 0, voiceNum - 1);
            procVoiceFlag = 0;
            for (v = voiceNum; v > 0; v--) {
                dsp_vptr = voices[v - 1];
                if (dsp_vptr->state != 0) {
                    pb = dsp_vptr->pb;
                    if (dsp_vptr->state == 1) {
                        dsp_vptr->pb->ve.currentDelta = 0x8000;
                        if (AdsrSetup(&dsp_vptr->adsr) != 0) {
                            SalSynthSendMessage(dsp_vptr, 0);
                            SalDeactivateVoice(dsp_vptr);
                            continue;
                        }
                        pb->src.currentAddressFrac = 0;
                        pb->src.last_samples[0] = 0;
                        pb->src.last_samples[1] = 0;
                        pb->src.last_samples[2] = 0;
                        pb->src.last_samples[3] = 0;
                        if ((dsp_vptr->flags & 0x80000000) != 0) {
                            memset(dsp_vptr->itdBuffer, 0, 0x40);
                            DCFlushRange(dsp_vptr->itdBuffer, 0x40);
                            pb->itd.targetShiftL = dsp_vptr->itdShiftL;
                            pb->itd.shiftL = dsp_vptr->itdShiftL;
                            pb->itd.targetShiftR = dsp_vptr->itdShiftR;
                            pb->itd.shiftR = dsp_vptr->itdShiftR;
                            pb->itd.flag = 1;
                        } else {
                            pb->itd.flag = 0;
                        }
                        switch (dsp_vptr->smp_info.compType) {
                        case 0:
                        case 4:
                        case 5: {
                            SNDADPCMinfo* adpcmInfo;
                            u8 i;
                            pb->addr.format = 0;
                            pb->adpcm.gain = 0;
                            adpcmInfo = (SNDADPCMinfo*)dsp_vptr->smp_info.extraData;
                            pb->adpcm.yn2 = 0;
                            pb->adpcm.yn1 = 0;
                            pb->adpcm.pred_scale = adpcmInfo->initialPS;
                            for (i = 0; i < 8; i++) {
                                pb->adpcm.a[i][0] = adpcmInfo->coefTab[i][0];
                                pb->adpcm.a[i][1] = adpcmInfo->coefTab[i][1];
                            }
                            addr = (base = (u32)dsp_vptr->smp_info.addr * 2) + 2;
                            dsp_vptr->playInfo.posHi = dsp_vptr->playInfo.posLo = 0;
                            if ((dsp_vptr->smp_info.compType == 4) || (dsp_vptr->smp_info.compType == 5)) {
                                pb->loopType = 1;
                            } else {
                                pb->adpcmLoop.loop_yn2 = adpcmInfo->loopY0;
                                pb->adpcmLoop.loop_yn1 = adpcmInfo->loopY1;
                                pb->adpcmLoop.loop_pred_scale = adpcmInfo->loopPS;
                                pb->loopType = 0;
                            }
                        } break;
                        case 1: {
                            DSPADPCMplusInfo* adpcmInfo;
                            u32 offset;
                            u8 i;
                            pb->addr.format = 0;
                            pb->adpcm.gain = 0;
                            offset = (dsp_vptr->smp_info.offset + 0xD) / 14;
                            adpcmInfo = (DSPADPCMplusInfo*)dsp_vptr->smp_info.extraData;
                            pb->adpcm.yn2 = adpcmInfo->blk[offset].Y0;
                            pb->adpcm.yn1 = adpcmInfo->blk[offset].Y1;
                            pb->adpcm.pred_scale = adpcmInfo->blk[offset].PS;
                            pb->adpcmLoop.loop_yn2 = adpcmInfo->loopY0;
                            pb->adpcmLoop.loop_yn1 = adpcmInfo->loopY1;
                            pb->adpcmLoop.loop_pred_scale = adpcmInfo->loopPS;
                            for (i = 0; i < 8; i++) {
                                pb->adpcm.a[i][0] = adpcmInfo->coefTab[i][0];
                                pb->adpcm.a[i][1] = adpcmInfo->coefTab[i][1];
                            }
                            addr = (base = (u32)dsp_vptr->smp_info.addr * 2) + offset * 16 + 2;
                            dsp_vptr->playInfo.posHi = offset * 0xE;
                            dsp_vptr->playInfo.posLo = 0;
                        } break;
                        case 3: {
                            u8 i;
                            pb->addr.format = 0x19;
                            pb->adpcm.gain = 0x100;
                            for (i = 0; i < 8; i++) {
                                pb->adpcm.a[i][0] = 0;
                                pb->adpcm.a[i][1] = 0;
                            }
                            addr = (u32)dsp_vptr->smp_info.offset + (base = (u32)dsp_vptr->smp_info.addr);
                            dsp_vptr->playInfo.posHi = dsp_vptr->smp_info.offset;
                            dsp_vptr->playInfo.posLo = 0;
                        } break;
                        case 2: {
                            u8 i;
                            pb->addr.format = 0xA;
                            pb->adpcm.gain = 0x800;
                            for (i = 0; i < 8; i++) {
                                pb->adpcm.a[i][0] = 0;
                                pb->adpcm.a[i][1] = 0;
                            }
                            addr = dsp_vptr->smp_info.offset + (base = (u32)dsp_vptr->smp_info.addr >> 1);
                            dsp_vptr->playInfo.posHi = dsp_vptr->smp_info.offset;
                            dsp_vptr->playInfo.posLo = 0;
                        } break;
                        default:
                            MUSY_ASSERT(FALSE);
                            break;
                        }
                        pb->addr.currentAddressHi = addr >> 16;
                        pb->addr.currentAddressLo = addr;
                        dsp_vptr->currentAddr = addr;
                        if (dsp_vptr->smp_info.loopLength != 0) {
                            u32 endAddr;
                            u32 loopAddr;

                            pb->addr.loopFlag = 1;
                            switch (dsp_vptr->smp_info.compType) {
                            case 0:
                            case 1:
                            case 4: {
                                u32 bn, bo;
                                bn = dsp_vptr->smp_info.loop / 14;
                                bo = dsp_vptr->smp_info.loop - (bn * 14);
                                loopAddr = base + bn * 16 + 2 + bo;
                                endAddr = dsp_vptr->smp_info.loop + dsp_vptr->smp_info.loopLength - 1;
                                bn = endAddr / 14;
                                bo = endAddr - (bn * 14);
                                endAddr = base + bn * 16 + 2 + bo;
                            } break;
                            default:
                                loopAddr = base + dsp_vptr->smp_info.loop;
                                endAddr = base + dsp_vptr->smp_info.loop + dsp_vptr->smp_info.loopLength - 1;
                                break;
                            }
                            pb->addr.loopAddressHi = loopAddr >> 16;
                            pb->addr.loopAddressLo = loopAddr;
                            pb->addr.endAddressHi = endAddr >> 16;
                            pb->addr.endAddressLo = endAddr;
                        } else {
                            u32 zeroAddr;

                            pb->addr.loopFlag = 0;
                            switch (dsp_vptr->smp_info.compType) {
                            case 0:
                            case 1:
                            case 4:
                            case 5: {
                                u32 bn, bo;
                                bn = dsp_vptr->smp_info.length / 14;
                                bo = dsp_vptr->smp_info.length - (bn * 14);
                                tmp_addr = base + bn * 16 + 2 + bo;
                                zeroAddr = (DspARAMZeroBuffer * 2) + 2;
                            } break;
                            case 3:
                                tmp_addr = base + dsp_vptr->smp_info.length;
                                zeroAddr = DspARAMZeroBuffer;
                                break;
                            case 2:
                                tmp_addr = base + dsp_vptr->smp_info.length;
                                zeroAddr = DspARAMZeroBuffer >> 1;
                                break;
                            default:
                                break;
                            }
                            pb->addr.loopAddressHi = zeroAddr >> 16;
                            pb->addr.loopAddressLo = zeroAddr;
                            pb->addr.endAddressHi = tmp_addr >> 16;
                            pb->addr.endAddressLo = tmp_addr;
                        }
                        pb->srcSelect = dsp_vptr->srcTypeSelect;
                        pb->coefSelect = dsp_vptr->srcCoefSelect;

                        pb->state = (mix_start = dsp_vptr->singleOffset) ? 0 : 1;
                        pb->mix.vL = dsp_vptr->lastVolL = dsp_vptr->volL;
                        pb->mix.vR = dsp_vptr->lastVolR = dsp_vptr->volR;
                        pb->mix.vS = dsp_vptr->lastVolS = dsp_vptr->volS;
                        pb->mix.vAuxAL = dsp_vptr->lastVolLa = dsp_vptr->volLa;
                        pb->mix.vAuxAR = dsp_vptr->lastVolRa = dsp_vptr->volRa;
                        pb->mix.vAuxAS = dsp_vptr->lastVolSa = dsp_vptr->volSa;

                        pb->mixerCtrl = (pb->mix.vAuxAS | (pb->mix.vAuxAL | pb->mix.vAuxAR)) != 0 ? 1 : 0;

                        pb->mix.vAuxBL = dsp_vptr->lastVolLb = dsp_vptr->volLb;
                        pb->mix.vAuxBR = dsp_vptr->lastVolRb = dsp_vptr->volRb;
                        pb->mix.vAuxBS = dsp_vptr->lastVolSb = dsp_vptr->volSb;
                        pb->mix.vDeltaL = 0;
                        pb->mix.vDeltaR = 0;
                        pb->mix.vDeltaS = 0;
                        pb->mix.vDeltaAuxAL = 0;
                        pb->mix.vDeltaAuxAR = 0;
                        pb->mix.vDeltaAuxAS = 0;
                        pb->mix.vDeltaAuxBL = 0;
                        pb->mix.vDeltaAuxBR = 0;
                        pb->mix.vDeltaAuxBS = 0;
                        if (stp->type == 0) {
                            if ((pb->mix.vAuxBS | (pb->mix.vAuxBL | pb->mix.vAuxBR)) != 0) {
                                pb->mixerCtrl |= 2;
                            }
                            if ((pb->mix.vAuxBS | (pb->mix.vS | pb->mix.vAuxAS)) != 0) {
                                pb->mixerCtrl |= 4;
                            }
                        } else {
                            pb->mixerCtrl |= 0x10;
                        }
                        dsp_vptr->state = 2;
                        newVoice = 1;
                    } else {
                        if ((dsp_vptr->smp_info.compType == 4) || (dsp_vptr->smp_info.compType == 5)) {
                            pb->adpcmLoop.loop_pred_scale = dsp_vptr->streamLoopPS;
                        }
                        if ((dsp_vptr->smp_info.loopLength == 0) &&
                            (dsp_vptr->playInfo.posHi >= dsp_vptr->smp_info.length)) {
                            SalSynthSendMessage(dsp_vptr, 0);
                            SalDeactivateVoice(dsp_vptr);
                            continue;
                        }
                        if (((dsp_vptr->changed[0] & 0x10) != 0) && (AdsrSetup(&dsp_vptr->adsr) != 0)) {
                            SalSynthSendMessage(dsp_vptr, 0);
                            SalDeactivateVoice(dsp_vptr);
                            continue;
                        }
                        if ((dsp_vptr->changed[0] & 1) != 0) {
                            sal_setup_dspvol(&pb->mix.vDeltaL, &dsp_vptr->lastVolL, dsp_vptr->volL);
                            sal_setup_dspvol(&pb->mix.vDeltaR, &dsp_vptr->lastVolR, dsp_vptr->volR);
                            sal_setup_dspvol(&pb->mix.vDeltaS, &dsp_vptr->lastVolS, dsp_vptr->volS);
                            needsDelta = 1;
                        } else {
                            pb->mix.vDeltaL = 0;
                            pb->mix.vDeltaR = 0;
                            pb->mix.vDeltaS = 0;
                            needsDelta = 0;
                        }
                        if ((dsp_vptr->changed[0] & 2) != 0) {
                            sal_setup_dspvol(&pb->mix.vDeltaAuxAL, &dsp_vptr->lastVolLa, dsp_vptr->volLa);
                            sal_setup_dspvol(&pb->mix.vDeltaAuxAR, &dsp_vptr->lastVolRa, dsp_vptr->volRa);
                            sal_setup_dspvol(&pb->mix.vDeltaAuxAS, &dsp_vptr->lastVolSa, dsp_vptr->volSa);

                            if ((pb->mix.vDeltaAuxAS | (pb->mix.vDeltaAuxAL | pb->mix.vDeltaAuxAR)) != 0) {
                                needsDelta = 1;
                                pb->mixerCtrl |= 1;
                            } else if ((pb->mix.vAuxAS | (pb->mix.vAuxAL | pb->mix.vAuxAR)) != 0) {
                                pb->mixerCtrl |= 1;
                            } else {
                                pb->mixerCtrl &= ~1;
                            }
                        } else {
                            pb->mix.vDeltaAuxAL = 0;
                            pb->mix.vDeltaAuxAR = 0;
                            pb->mix.vDeltaAuxAS = 0;
                            if ((pb->mixerCtrl & 1) && (pb->mix.vAuxAS | (pb->mix.vAuxAL | pb->mix.vAuxAR)) == 0) {
                                pb->mixerCtrl &= ~1;
                            }
                        }
                        if ((dsp_vptr->changed[0] & 4) != 0) {
                            sal_setup_dspvol(&pb->mix.vDeltaAuxBL, &dsp_vptr->lastVolLb, dsp_vptr->volLb);
                            sal_setup_dspvol(&pb->mix.vDeltaAuxBR, &dsp_vptr->lastVolRb, dsp_vptr->volRb);
                            sal_setup_dspvol(&pb->mix.vDeltaAuxBS, &dsp_vptr->lastVolSb, dsp_vptr->volSb);

                            if (stp->type == 0) {
                                if ((pb->mix.vDeltaAuxBS | (pb->mix.vDeltaAuxBL | pb->mix.vDeltaAuxBR)) != 0) {
                                    needsDelta = 1;
                                    pb->mixerCtrl |= 2;
                                } else if ((pb->mix.vAuxBS | (pb->mix.vAuxBL | pb->mix.vAuxBR)) != 0) {
                                    pb->mixerCtrl |= 2;
                                } else {
                                    pb->mixerCtrl &= ~2;
                                }
                            } else if ((pb->mix.vDeltaAuxBL | pb->mix.vDeltaAuxBR) != 0) {
                                needsDelta = 1;
                            }
                        } else {
                            pb->mix.vDeltaAuxBL = 0;
                            pb->mix.vDeltaAuxBR = 0;
                            pb->mix.vDeltaAuxBS = 0;
                            if (stp->type == 0) {
                                if ((pb->mixerCtrl & 2) && (pb->mix.vAuxBS | (pb->mix.vAuxBL | pb->mix.vAuxBR)) == 0) {
                                    pb->mixerCtrl &= ~2;
                                }
                            }
                        }
                        if (needsDelta != 0) {
                            pb->mixerCtrl |= 8;
                        } else {
                            pb->mixerCtrl &= ~8;
                        }
                        if (stp->type == 0) {
                            if ((pb->mix.vS != 0) || (pb->mix.vDeltaS != 0) || (pb->mix.vAuxAS != 0) ||
                                (pb->mix.vDeltaAuxAS != 0) || (pb->mix.vAuxBS != 0) || (pb->mix.vDeltaAuxBS != 0)) {
                                pb->mixerCtrl |= 4;
                            } else {
                                pb->mixerCtrl &= ~4;
                            }
                        }
                        if ((dsp_vptr->changed[0] & 0x200) != 0) {
                            pb->itd.targetShiftL = dsp_vptr->itdShiftL;
                            pb->itd.targetShiftR = dsp_vptr->itdShiftR;
                        }
                        if ((dsp_vptr->changed[0] & 0x100) != 0) {
                            pb->srcSelect = dsp_vptr->srcTypeSelect;
                        }
                        if ((dsp_vptr->changed[0] & 0x80) != 0) {
                            pb->coefSelect = dsp_vptr->srcCoefSelect;
                        }
                        mix_start = 0;
                        newVoice = 0;
                        dsp_vptr->currentAddr = (pb->addr.currentAddressHi << 16) | pb->addr.currentAddressLo;
                    }
                    if ((dsp_vptr->changed[mix_start] & 0x40) != 0) {
                        AdsrRelease(&dsp_vptr->adsr);
                    }
                    if ((dsp_vptr->changed[mix_start] & 8) != 0) {
                        pb->src.ratioHi = dsp_vptr->pitch[mix_start] >> 16;
                        pb->src.ratioLo = dsp_vptr->pitch[mix_start];
                        dsp_vptr->playInfo.pitch = dsp_vptr->pitch[mix_start];
                    }
                    VoiceDone = AdsrHandle(&dsp_vptr->adsr, &pb->ve.currentVolume, &pb->ve.currentDelta);
                    old_adsr_delta = pb->ve.currentDelta;
                    for (s = 0; s < 5; s++) {
                        pb->update.updNum[s] = 0;
                    }
                    pptr = (u16*)dsp_vptr->patchData;
                    pend = (u16*)((u32)dsp_vptr->patchData + 0x80);
                    if (mix_start != 0) {
                        MUSY_ASSERT((pptr + 2) <= pend);
                        pptr[0] = 7;
                        pptr[1] = 1;
                        pptr += 2;
                        pb->update.updNum[mix_start]++;
                    }
                    sal_update_hostplayinfo(dsp_vptr);
                    for (s = mix_start + 1; s < 5; s++) {
                        if (VoiceDone != 0) {
                            MUSY_ASSERT((pptr + 2) <= pend);
                            pptr[0] = 7;
                            pptr[1] = 0;
                            pptr += 2;
                            pb->update.updNum[s]++;
                            SalSynthSendMessage(dsp_vptr, 0);
                            SalDeactivateVoice(dsp_vptr);
                            break;
                        } else {
                            if ((dsp_vptr->changed[s] & 0x20) != 0) {
                                AdsrStartRelease(&dsp_vptr->adsr, 10);
                                dsp_vptr->postBreak = 1;
                            }
                            if (dsp_vptr->postBreak == 0) {
                                if ((dsp_vptr->changed[s] & 0x40) != 0) {
                                    AdsrRelease(&dsp_vptr->adsr);
                                }
                                if ((dsp_vptr->changed[s] & 8) != 0) {
                                    MUSY_ASSERT((pptr + 4) <= pend);
                                    pptr[0] = 0x53;
                                    pptr[1] = dsp_vptr->pitch[s] >> 16;
                                    pptr[2] = 0x54;
                                    pptr[3] = dsp_vptr->pitch[s];
                                    pptr += 4;
                                    pb->update.updNum[s] += 2;
                                    dsp_vptr->playInfo.pitch = dsp_vptr->pitch[s];
                                }
                            }
                            current_delta = dsp_vptr->adsr.currentDelta;
                            VoiceDone = AdsrHandle(&dsp_vptr->adsr, &adsr_start, &adsr_delta);
                            if (old_adsr_delta == adsr_delta) {
                                if (current_delta != 0) {
                                    MUSY_ASSERT((pptr + 2) <= pend);
                                    pptr[0] = 0x32;
                                    pptr[1] = adsr_start;
                                    pptr += 2;
                                    pb->update.updNum[s]++;
                                }
                            } else {
                                MUSY_ASSERT((pptr + 4) <= pend);
                                pptr[0] = 0x32;
                                pptr[1] = adsr_start;
                                pptr[2] = 0x33;
                                pptr[3] = adsr_delta;
                                pptr += 4;
                                pb->update.updNum[s] += 2;
                                old_adsr_delta = adsr_delta;
                            }
                            sal_update_hostplayinfo(dsp_vptr);
                        }
                    }
                    if (VoiceDone != 0) {
                        SalSynthSendMessage(dsp_vptr, 0);
                        SalDeactivateVoice(dsp_vptr);
                    }
                    DCStoreRangeNoSync(dsp_vptr->patchData, (u32)pptr - (u32)dsp_vptr->patchData);
                    cyclesUsed += MixerCycles[pb->mixerCtrl] + 0x4FE;
                    switch (pb->src.ratioHi) {
                    case 0:
                    case 1:
                        cyclesUsed += SRCCycles[pb->src.ratioHi][pb->srcSelect];
                        break;
                    default:
                        cyclesUsed += SRCCycles[2][pb->srcSelect];
                        break;
                    }
                    for (s = 0; s < 5; s++) {
                        cyclesUsed += pb->update.updNum[s] * 4;
                    }
                    if (cyclesUsed > (__OSBusClock / 400)) {
                        if ((newVoice == 0) && (VoiceDone == 0)) {
                            HandleDepopVoice(stp, dsp_vptr);
                        }
                        SalDeactivateVoice(dsp_vptr);
                        SalSynthSendMessage(dsp_vptr, 1);
                        for (v = v - 1; v > 0; v--) {
                            if (voices[v - 1]->state == 2) {
                                HandleDepopVoice(stp, voices[v - 1]);
                            }
                            SalDeactivateVoice(voices[v - 1]);
                            SalSynthSendMessage(voices[v - 1], 1);
                        }
                        for (st1 = st + 1; st1 < 8; st1++) {
                            if (DspStudio[st1].state == 1) {
                                for (dsp_vptr = DspStudio[st1].voiceRoot; dsp_vptr; dsp_vptr = next_dsp_vptr) {
                                    next_dsp_vptr = dsp_vptr->next;
                                    if (dsp_vptr->state == 2) {
                                        HandleDepopVoice(&DspStudio[st1], dsp_vptr);
                                    }
                                    SalDeactivateVoice(dsp_vptr);
                                    SalSynthSendMessage(dsp_vptr, 1);
                                }
                            }
                        }
                        break;
                    } else {
                        if (!last_pb) {
                            DSP_CMD_ENSURE(3)

                            DspCmdPtr[0] = 2;
                            DspCmdPtr[1] = (u32)pb >> 16;
                            DspCmdPtr[2] = (u32)pb;
                            DspCmdPtr += 3;
                            procVoiceFlag = 1;
                        } else {
                            last_pb->nextHi = (u32)pb >> 16;
                            last_pb->nextLo = (u32)pb;
                            procVoiceFlag = 1;
                            DCFlushRangeNoSync(last_pb, sizeof(_PB));
                        }
                        last_pb = pb;
                    }
                }
            }
            if (procVoiceFlag != 0) {
                DSP_CMD_ENSURE(1)

                *DspCmdPtr++ = 3;
            }
            if (last_pb) {
                last_pb->nextHi = 0;
                last_pb->nextLo = 0;
                DCFlushRangeNoSync(last_pb, sizeof(_PB));
            }
            getAuxFrame = (SalAuxFrame + 1) % 3;
            if (stp->auxAHandler) {
                DSP_CMD_ENSURE(5)

                DspCmdPtr[0] = 4;
                DspCmdPtr[1] = (u32)stp->auxA[SalAuxFrame] >> 16;
                DspCmdPtr[2] = (u32)stp->auxA[SalAuxFrame];
                DspCmdPtr[3] = (u32)stp->auxA[getAuxFrame] >> 16;
                DspCmdPtr[4] = (u32)stp->auxA[getAuxFrame];
                DspCmdPtr += 5;
            }
            if (stp->type == 0) {
                if (stp->auxBHandler) {
                    DSP_CMD_ENSURE(5)

                    DspCmdPtr[0] = 5;
                    DspCmdPtr[1] = (u32)stp->auxB[SalAuxFrame] >> 16;
                    DspCmdPtr[2] = (u32)stp->auxB[SalAuxFrame];
                    DspCmdPtr[3] = (u32)stp->auxB[getAuxFrame] >> 16;
                    DspCmdPtr[4] = (u32)stp->auxB[getAuxFrame];
                    DspCmdPtr += 5;
                }
            } else {
                DSP_CMD_ENSURE(5)

                DspCmdPtr[0] = 16;
                DspCmdPtr[1] = (u32)stp->auxB[SalFrame] >> 16;
                DspCmdPtr[2] = (u32)stp->auxB[SalFrame];
                DspCmdPtr[3] = (u32)stp->auxB[SalFrame ^ 1] >> 16;
                DspCmdPtr[4] = (u32)stp->auxB[SalFrame ^ 1];
                DspCmdPtr += 5;
            }
            DSP_CMD_ENSURE(3)

            DspCmdPtr[0] = 6;
            DspCmdPtr[1] = (u32)stp->main[SalFrame] >> 16;
            DspCmdPtr[2] = (u32)stp->main[SalFrame];
            DspCmdPtr += 3;
            spb = (_SPB*)stp->spb;
            DoDepopFade((s32*)&spb->dpopLHi, (s16*)&spb->dpopLDelta, &stp->hostDPopSum.l);
            DoDepopFade((s32*)&spb->dpopRHi, (s16*)&spb->dpopRDelta, &stp->hostDPopSum.r);
            DoDepopFade((s32*)&spb->dpopSHi, (s16*)&spb->dpopSDelta, &stp->hostDPopSum.s);
            DoDepopFade((s32*)&spb->dpopALHi, (s16*)&spb->dpopALDelta, &stp->hostDPopSum.lA);
            DoDepopFade((s32*)&spb->dpopARHi, (s16*)&spb->dpopARDelta, &stp->hostDPopSum.rA);
            DoDepopFade((s32*)&spb->dpopASHi, (s16*)&spb->dpopASDelta, &stp->hostDPopSum.sA);
            DoDepopFade((s32*)&spb->dpopBLHi, (s16*)&spb->dpopBLDelta, &stp->hostDPopSum.lB);
            DoDepopFade((s32*)&spb->dpopBRHi, (s16*)&spb->dpopBRDelta, &stp->hostDPopSum.rB);
            DoDepopFade((s32*)&spb->dpopBSHi, (s16*)&spb->dpopBSDelta, &stp->hostDPopSum.sB);
            DCFlushRangeNoSync(spb, sizeof(_SPB));
        }
    }
    DSP_CMD_ENSURE(3)

    DspCmdPtr[0] = 17;
    DspCmdPtr[1] = (u32)DspSurround >> 16;
    DspCmdPtr[2] = (u32)DspSurround;
    DspCmdPtr += 3;
    for (st = 0; st < 8; st++) {
        if ((DspStudio[st].state == 1) && (DspStudio[st].isMaster != 0)) {
            DSP_CMD_ENSURE(3)

            DspCmdPtr[0] = 9;
            DspCmdPtr[1] = (u32)DspStudio[st].main[SalFrame] >> 16;
            DspCmdPtr[2] = (u32)DspStudio[st].main[SalFrame];
            DspCmdPtr += 3;
        }
    }
    DSP_CMD_ENSURE(5)

    {
        u16 size;
        DspCmdPtr[0] = 14;
        DspCmdPtr[1] = (u32)DspSurround >> 16;
        DspCmdPtr[2] = (u32)DspSurround;
        DspCmdPtr[3] = (u32)dest >> 16;
        DspCmdPtr[4] = (u32)dest;
        DspCmdPtr += 5;
        *DspCmdPtr++ = 15;
        size = (((u32)DspCmdPtr - (u32)DspCmdCurBase) + 3) & 0xFFFC;
        if (DspCmdLastLoad) {
            DspCmdLastLoad[3] = size;
            DCStoreRangeNoSync(DspCmdLastBase, DspCmdLastSize);
        } else {
            DspCmdFirstSize = size;
        }
    }
    DCStoreRangeNoSync(DspCmdCurBase, (u32)DspCmdPtr - (u32)DspCmdCurBase);
}

void SalSynthSendMessage(DSPvoice* voice, u32 message) {
    if (SalMessageCallback != NULL) {
        SalMessageCallback(message, voice->mesgCallBackUserValue);
    }
}

void SalActivateVoice(DSPvoice* voice, u8 studio) {
    if (voice->state != 0) {
        SalDeactivateVoice(voice);
        voice->changed[0] |= 0x20;
    }
    voice->postBreak = 0;
    if ((voice->next = DspStudio[studio].voiceRoot) != NULL) {
        voice->next->prev = voice;
    }
    voice->prev = NULL;
    DspStudio[studio].voiceRoot = voice;
    voice->state = 1;
    voice->studio = studio;
}

void SalDeactivateVoice(DSPvoice* voice) {
    if (voice->state == 0) {
        return;
    }
    if (voice->prev != NULL) {
        voice->prev->next = voice->next;
    } else {
        DspStudio[voice->studio].voiceRoot = voice->next;
    }
    if (voice->next != NULL) {
        voice->next->prev = voice->prev;
    }
    voice->state = 0;
}

u32 SalAddStudioInput(DSPstudioinfo* stp, SND_STUDIO_INPUT* desc) {
    if (stp->numInputs < 7) {
        stp->in[stp->numInputs].studio = desc->srcStudio;
        stp->in[stp->numInputs].vol = ((u16)desc->vol << 8) | ((u16)desc->vol << 1);
        stp->in[stp->numInputs].volA = ((u16)desc->volA << 8) | ((u16)desc->volA << 1);
        stp->in[stp->numInputs].volB = ((u16)desc->volB << 8) | ((u16)desc->volB << 1);
        stp->in[stp->numInputs].desc = desc;
        stp->numInputs++;
        return 1;
    }
    return 0;
}

u32 SalRemoveStudioInput(DSPstudioinfo* stp, SND_STUDIO_INPUT* desc) {
    long i;

    for (i = 0; i < stp->numInputs; i++) {
        if (stp->in[i].desc == desc) {
            for (; i <= stp->numInputs - 2; i++) {
                stp->in[i] = stp->in[i + 1];
            }
            stp->numInputs--;
            return 1;
        }
    }
    return 0;
}

void SalHandleAuxProcessing(void) {
    u8 st;
    s32* work;
    DSPstudioinfo* sp;
    SND_AUX_INFO ai;

    sp = &DspStudio[0];
    for (st = 0; st < 8; ++st, ++sp) {
        if (sp->state != 1) {
            continue;
        }
        if (sp->auxAHandler != NULL) {
            work = sp->auxA[(SalAuxFrame + 2) % 3];
            ai.data.bufferUpdate.left = work;
            ai.data.bufferUpdate.right = work + 0xA0;
            ai.data.bufferUpdate.surround = work + 0x140;
            sp->auxAHandler(0, &ai, sp->auxAUser);
            DCFlushRangeNoSync(work, 0x780);
        }
        if (sp->type == 0 && sp->auxBHandler != NULL) {
            work = sp->auxB[(SalAuxFrame + 2) % 3];
            ai.data.bufferUpdate.left = work;
            ai.data.bufferUpdate.right = work + 0xA0;
            ai.data.bufferUpdate.surround = work + 0x140;
            sp->auxBHandler(0, &ai, sp->auxBUser);
            DCFlushRangeNoSync(work, 0x780);
        }
    }
}

#ifdef __cplusplus
}
#endif
