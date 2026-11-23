#include <musyx_internal.h>
#include <string.h>

#ifdef __cplusplus
extern "C" {
#endif

// MusyX macro interpreter: runs the macro steps of a voice, the active and time queue lists of macros.
// Follows the AxioDL MusyX synthmacros.c (via refs/pkmn-colosseum), but this version is older:
// it has no mcmd* wrappers for most commands (they are cases of MacHandleActive),
// and the select-source commands share one SelectSource function.

#define FLT_EPSILON 1.19209290e-7F

typedef struct SYNTH_ITD SYNTH_ITD;

static u8 DebugMacroSteps;
static SYNTH_VOICE* MacActiveMacroRoot;
static SYNTH_VOICE* MacTimeQueueRoot;
static u64 MacRealTime;

extern void (*SynthMessageCallback)(u32, u32);
extern f32 DspDLSVolTab[129];

void SynthForceLowPrecisionUpdate(SYNTH_VOICE* svoice);
void SynthStartSynthJobHandling(SYNTH_VOICE* svoice);
void SynthInitPortamento(SYNTH_VOICE* svoice);
void SynthFXCloneMidiSetup(SYNTH_VOICE* dest, SYNTH_VOICE* src);
void* DataGetMacro(u16 mid);
void* DataGetCurve(u16 cid);
s32 DataGetSample(u16 sid, SAMPLE_INFO* newsmp);
void HwSetADSR(u32 v, void* adsr, u8 mode);
void HwSetSRCType(u32 v, u8 salSRCType);
void HwSetPolyPhaseFilter(u32 v, u8 salCoefSel);
u32 HwFrq2Pitch(u32 frq);
u16 SeqGetMIDIPriority(u8 set, u8 channel);
u16 SndRand(void);
void SndConvertMs(u32* time);
void SndConvertTicks(u32* time, SYNTH_VOICE* voice);
u32 SndConvert2Ms(u32 time);

u32 MacStart(u16 macid, u8 priority, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi, u8 midiSet,
             u8 section, u16 step, u16 trackid, u8 new_vid, u8 vGroup, u8 studio, u32 itd);
void MacHandle(u32 deltaTime);
void MacInit(void);
void MacSampleEndNotify(SYNTH_VOICE* sv);
void MacSetExternalKeyoff(SYNTH_VOICE* sv);
void MacSetPedalState(SYNTH_VOICE* svoice, u32 state);
void MacMakeActive(SYNTH_VOICE* svoice);
void TimeQueueAdd(SYNTH_VOICE* svoice);
void UnYieldMacro(SYNTH_VOICE* svoice, u32 disableUpdate);
static void DoSetPitch(SYNTH_VOICE* svoice);

static u32 McmdEndOfMacro(SYNTH_VOICE* svoice) {
    VidRemoveVoiceReferences(svoice);
    VoiceFree(svoice);
    return 1;
}

u32 McmdWait(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 w;
    u32 ms;

    if ((ms = (u16)(cstep->para[1] >> 0x10))) {
        if (((u8)(cstep->para[0] >> 8) & 1)) {
            if (svoice->cFlags & 8) {
                if (!(svoice->cFlags & 0x10000000000ULL)) {
                    return 0;
                }
                svoice->cFlags |= 0x40000000000ULL;
            }
            svoice->cFlags |= 4;
        } else {
            svoice->cFlags &= ~4ULL;
        }

        if (((u8)(cstep->para[0] >> 0x18) & 1)) {
            if (!(svoice->cFlags & 0x20) && !HwIsActive(svoice->id & 0xFF)) {
                return 0;
            }
            svoice->cFlags |= 0x40000;
        } else {
            svoice->cFlags &= ~0x40000ULL;
        }

        if (((u8)(cstep->para[0] >> 0x10)) & 1) {
            ms = SndRand() % ms;
        }

        if (ms != 0xFFFF) {
            if ((w = ((u8)(cstep->para[1] >> 0x8) & 1) != 0)) {
                SndConvertMs(&ms);
            } else {
                SndConvertTicks(&ms, svoice);
            }

            if (w != 0) {
                if ((u8)cstep->para[1] & 1) {
                    svoice->wait = svoice->macStartTime + ms;
                } else {
                    svoice->wait = MacRealTime + ms;
                }
            } else {
                if ((u8)cstep->para[1] & 1) {
                    svoice->wait = ms;
                } else {
                    svoice->wait = svoice->waitTime + ms;
                }
            }

            if (!(svoice->wait > MacRealTime)) {
                svoice->waitTime = svoice->wait;
                svoice->wait = 0;
            }
        } else {
            svoice->wait = (u64)-1;
        }

        if (svoice->wait != 0) {
            if (svoice->wait != (u64)-1) {
                TimeQueueAdd(svoice);
            }
            MacMakeInactive(svoice, 1);
            return 1;
        }
    }

    return 0;
}

void McmdLoop(SYNTH_VOICE* svoice, MSTEP* cstep) {
    if (svoice->loop == 0) {
        if ((u8)(cstep->para[0] >> 16) & 1) {
            svoice->loop = SndRand() % (u16)(cstep->para[1] >> 16);
        } else {
            svoice->loop = (u16)(cstep->para[1] >> 16);
        }

        if (svoice->loop == 0xFFFF) {
            goto skip;
        }
        ++svoice->loop;
    } else if (svoice->loop == 0xFFFF) {
        goto skip;
    }

    if (--svoice->loop == 0) {
        return;
    }
skip:
    if (((u8)(cstep->para[0] >> 8) & 1) != 0 && (svoice->cFlags & 0x10000000008ULL) == 0x8ULL) {
        svoice->loop = 0;
    } else if (((u8)(cstep->para[0] >> 0x18) & 1) && (svoice->cFlags & 0x20) == 0 &&
               !HwIsActive(svoice->id & 0xFF)) {
        svoice->loop = 0;
    } else {
        svoice->curAddr = svoice->addr + ((u16)cstep->para[1]);
    }
}

void McmdPlayMacro(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s32 key;
    u32 new_child;

    key = ((u32)svoice->orgNote + (s8)(u8)(cstep->para[0] >> 8));
    key = (key < 0) ? 0 : key > 0x7f ? 0x7f : key;

    if (svoice->fxFlag != 0) {
        key |= 0x80;
    }

    svoice->block = 1;
    new_child = MacStart((u16)(cstep->para[0] >> 0x10), (u8)(cstep->para[1] >> 0x10), (u8)(cstep->para[1] >> 0x18),
                         svoice->allocId, (u8)key, (u8)(svoice->volume >> 0x10), (u8)(svoice->panning[0] >> 0x10),
                         svoice->midi, svoice->midiSet, svoice->section, (u16)cstep->para[1], (u16)svoice->track, 0,
                         svoice->vGroup, svoice->studio, svoice->itdMode == 0);
    svoice->block = 0;
    if (new_child != 0xFFFFFFFF) {
        svoice->lastVID = SynthVoice[(u8)new_child].vidList->vid;
        SynthVoice[(u8)new_child].parent = svoice->id;
        if (svoice->child != (u32)-1) {
            SynthVoice[(u8)new_child].child = svoice->child;
            SynthVoice[(u8)svoice->child].parent = new_child;
        }
        svoice->child = new_child;
        if (svoice->fxFlag != 0) {
            SynthFXCloneMidiSetup(&SynthVoice[(u8)new_child], svoice);
        }
    } else {
        svoice->lastVID = (u32)-1;
    }
}

void McmdStartSample(SYNTH_VOICE* svoice, MSTEP* cstep) {
    static SAMPLE_INFO newsmp;
    u16 smp;

    smp = (u16)(cstep->para[0] >> 8);
    if (DataGetSample(smp, &newsmp) != 0) {
        return;
    }

    switch ((u8)(cstep->para[0] >> 0x18)) {
    case 0:
        newsmp.offset = cstep->para[1];
        break;
    case 1:
        newsmp.offset = ((u8)(0x7f - (svoice->volume >> 0x10)) * (u32)cstep->para[1]) / 0x7f;
        break;
    case 2:
        newsmp.offset = ((u8)((svoice->volume >> 0x10)) * (u32)cstep->para[1]) / 0x7f;
        break;
    default:
        newsmp.offset = 0;
        break;
    }

    if (newsmp.offset >= newsmp.length) {
        newsmp.offset = newsmp.length - 1;
    }

    HwInitSamplePlayback(svoice->id & 0xFF, smp, &newsmp, (svoice->cFlags & 0x100) == 0,
                         ((u32)svoice->prio << 24) | ((u32)svoice->age >> 15), svoice->id,
                         (svoice->cFlags & 0x80000000000ULL) == 0, svoice->itdMode);

    svoice->sInfo = newsmp.info;
    svoice->unk_124 = (u32)newsmp.addr;

    if (svoice->playFrq != (u32)-1) {
        DoSetPitch(svoice);
    }
    svoice->cFlags |= 0x20;
    SynthKeyStateUpdate(svoice);
}

void McmdVibrato(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 time;
    s8 kr;
    s8 cr;

    if ((u8)(cstep->para[0] >> 0x18) & 3) {
        svoice->cFlags |= 0x4000;
    } else {
        svoice->cFlags &= ~0x4000ULL;
    }

    time = (u16)(cstep->para[1] >> 0x10);
    if ((u8)(cstep->para[1] >> 8) & 1) {
        SndConvertMs(&time);
    } else {
        SndConvertTicks(&time, svoice);
    }

    if (time) {
        svoice->cFlags |= 0x2000;
        svoice->vibPeriod = time;

        kr = (s8)(cstep->para[0] >> 8);
        cr = (s8)(cstep->para[0] >> 16);

        if (kr < 0) {
            if (cr < 0) {
                svoice->vibCentRange = -cr;
            } else {
                svoice->vibCentRange = cr;
            }

            svoice->vibKeyRange = -kr;
            svoice->vibCurTime = svoice->vibPeriod / 2;
        } else {
            if (cr < 0) {
                if (kr == 0) {
                    svoice->vibCentRange = -cr;
                    svoice->vibCurTime = svoice->vibPeriod / 2;
                } else {
                    --kr;
                    svoice->vibCentRange = 100 - cr;
                    svoice->vibCurTime = 0;
                }
            } else {
                svoice->vibCentRange = cr;
                svoice->vibCurTime = 0;
            }
            svoice->vibKeyRange = kr;
        }
    } else {
        svoice->cFlags &= ~0x2000ULL;
    }
}

// TODO: two instructions swapped in the third branch: the srwi of sInfo is scheduled before the add of key
// (the debug build in musyxD.a has the same statement order, declarations and names as here). The original's
// srwi is probably a srwi and a clrlwi that the peephole pass folded after scheduling (see Instruction order in
// docs/matching/register-allocation.md). The permuter matched it with a dead `frq =` in a chained assignment to
// oKey, which the debug build rules out.
static void DoSetPitch(SYNTH_VOICE* svoice) {
    u32 f;
    u32 of;
    u32 i;
    u32 frq;
    u32 ofrq;
    u32 no;
    s32 key;
    u8 oKey;
    static u16 kf[13] = {
        4096, 4339, 4597, 4871, 5160, 5467, 5792, 6137, 6502, 6888, 7298, 7732, 8192,
    };

    frq = svoice->playFrq & 0xFFFFFF;
    ofrq = svoice->sInfo & 0xFFFFFF;
    if (ofrq == frq) {
        svoice->curNote = (u8)(svoice->sInfo >> 24);
        svoice->curDetune = 0;
    } else if (ofrq < frq) {
        f = (frq << 12) / ofrq;
        of = f >> 12;

        for (no = 0; no < 11; no++) {
            if (of < (1u << (no + 1))) {
                break;
            }
        }

        f /= (1u << no);

        for (i = 11;; i--) {
            if (f > kf[i]) {
                break;
            }
        }

        svoice->curNote = (svoice->sInfo >> 24) + (no * 12) + i;
        svoice->curDetune = ((f - kf[i]) * 100) / (kf[i + 1] - kf[i]);
    } else {
        f = (ofrq << 12) / frq;
        of = f >> 12;

        for (no = 0; no < 11; no++) {
            if (of < (1u << (no + 1))) {
                break;
            }
        }

        f /= (1u << no);

        for (i = 11;; i--) {
            if (f > kf[i]) {
                break;
            }
        }

        key = i + (no * 12);
        oKey = (u8)(svoice->sInfo >> 24);
        if (key > oKey) {
            svoice->curNote = svoice->curDetune = 0;
        } else {
            svoice->curNote = oKey - key;
            svoice->curDetune = ((kf[i] - f) * 100) / (kf[i + 1] - kf[i]);
        }
    }
}

void McmdSetADSR(SYNTH_VOICE* svoice, MSTEP* cstep) {
    ADSR_INFO adsr;
    ADSR_INFO* adsr_ptr;
    s32 ascale;
    s32 dscale;
    f32 sScale;

    if ((adsr_ptr = (ADSR_INFO*)DataGetCurve((u16)(cstep->para[0] >> 8))) != 0) {
        if (!(u8)(cstep->para[0] >> 24)) {
            adsr.data.linear.atime = adsr_ptr->data.linear.atime >> 8 | adsr_ptr->data.linear.atime << 8;
            adsr.data.linear.dtime = adsr_ptr->data.linear.dtime >> 8 | adsr_ptr->data.linear.dtime << 8;
            adsr.data.linear.slevel = adsr_ptr->data.linear.slevel >> 8 | adsr_ptr->data.linear.slevel << 8;
            adsr.data.linear.rtime = adsr_ptr->data.linear.rtime >> 8 | adsr_ptr->data.linear.rtime << 8;
            HwSetADSR(svoice->id & 0xFF, &adsr, 0);
        } else {
            sScale = DspDLSVolTab[(u16)(adsr_ptr->data.dls.slevel >> 8 | adsr_ptr->data.dls.slevel << 8) >> 5];
            adsr.data.dls.atime = ((u8*)&adsr_ptr->data.dls.atime)[0] | ((u8*)&adsr_ptr->data.dls.atime)[1] << 8 |
                                  ((u8*)&adsr_ptr->data.dls.atime)[2] << 16 |
                                  ((u8*)&adsr_ptr->data.dls.atime)[3] << 24;
            adsr.data.dls.dtime = ((u8*)&adsr_ptr->data.dls.dtime)[0] | ((u8*)&adsr_ptr->data.dls.dtime)[1] << 8 |
                                  ((u8*)&adsr_ptr->data.dls.dtime)[2] << 16 |
                                  ((u8*)&adsr_ptr->data.dls.dtime)[3] << 24;
            adsr.data.dls.slevel = (u16)(s32)(4096.f * sScale);
            adsr.data.dls.rtime = adsr_ptr->data.dls.rtime >> 8 | adsr_ptr->data.dls.rtime << 8;
            ascale = ((u8*)&adsr_ptr->data.dls.ascale)[0] | ((u8*)&adsr_ptr->data.dls.ascale)[1] << 8 |
                     ((u8*)&adsr_ptr->data.dls.ascale)[2] << 16 | ((u8*)&adsr_ptr->data.dls.ascale)[3] << 24;
            dscale = ((u8*)&adsr_ptr->data.dls.dscale)[0] | ((u8*)&adsr_ptr->data.dls.dscale)[1] << 8 |
                     ((u8*)&adsr_ptr->data.dls.dscale)[2] << 16 | ((u8*)&adsr_ptr->data.dls.dscale)[3] << 24;

            if (ascale != (s32)0x80000000) {
                adsr.data.dls.atime += (s32)(FLT_EPSILON * svoice->orgVolume * ascale);
            }
            if (dscale != (s32)0x80000000) {
                adsr.data.dls.dtime += (s32)(0.0078125f * svoice->orgNote * dscale);
            }

            HwSetADSR(svoice->id & 0xFF, &adsr, 1);
        }

        svoice->cFlags |= 0x100;
    }
}

static s32 midi2TimeTab[129] = {
    0,      10,     20,     30,     40,     50,     60,     70,     80,     90,     100,    110,    110,    120,
    130,    140,    150,    160,    170,    190,    200,    220,    230,    250,    270,    290,    310,    330,
    350,    380,    410,    440,    470,    500,    540,    580,    620,    660,    710,    760,    820,    880,
    940,    1000,   1000,   1100,   1200,   1300,   1400,   1500,   1600,   1700,   1800,   2000,   2100,   2300,
    2400,   2600,   2800,   3000,   3200,   3500,   3700,   4000,   4300,   4600,   4900,   5300,   5700,   6100,
    6500,   7000,   7500,   8100,   8600,   9300,   9900,   10000,  11000,  12000,  13000,  14000,  15000,  16000,
    17000,  18000,  19000,  21000,  22000,  24000,  26000,  28000,  30000,  32000,  34000,  37000,  39000,  42000,
    45000,  49000,  50000,  55000,  60000,  65000,  70000,  75000,  80000,  85000,  90000,  95000,  100000, 105000,
    110000, 115000, 120000, 125000, 130000, 135000, 140000, 145000, 150000, 155000, 160000, 165000, 170000, 175000,
    180000, 0,
};

static void McmdSetADSRFromCtrl(SYNTH_VOICE* svoice, MSTEP* cstep) {
    f32 sScale;
    ADSR_INFO adsr;

    sScale = DspDLSVolTab[InpGetMidiCtrl(cstep->para[0] >> 24, svoice->midi, svoice->midiSet) >> 7];
    adsr.data.dls.atime = midi2TimeTab[InpGetMidiCtrl(cstep->para[0] >> 8, svoice->midi, svoice->midiSet) >> 7];
    adsr.data.dls.dtime = midi2TimeTab[InpGetMidiCtrl(cstep->para[0] >> 16, svoice->midi, svoice->midiSet) >> 7];
    adsr.data.dls.slevel = 193 - DspScale2IndexTab[(u32)(1023.f * sScale)];
    adsr.data.dls.rtime = midi2TimeTab[InpGetMidiCtrl((u8)cstep->para[1], svoice->midi, svoice->midiSet) >> 7];
    adsr.data.dls.ascale = (s32)0x80000000;
    adsr.data.dls.dscale = (s32)0x80000000;
    HwSetADSR((u8)svoice->id, &adsr, 2);
    svoice->cFlags |= 0x100;
}

void McmdSetPitchADSR(SYNTH_VOICE* svoice, MSTEP* cstep) {
    ADSR_INFO adsr;
    ADSR_INFO* adsr_ptr;
    u32 sl;
    s32 ascale;
    s32 dscale;

    if ((adsr_ptr = (ADSR_INFO*)DataGetCurve((u16)(cstep->para[0] >> 8))) == 0) {
        return;
    }

    svoice->pitchADSRRange = ((s8)cstep->para[1] << 8);

    if (svoice->pitchADSRRange >= 0) {
        svoice->pitchADSRRange += ((s16)(s8)(cstep->para[1] >> 8) << 8) / 100;
    } else {
        svoice->pitchADSRRange -= ((s16)(s8)(cstep->para[1] >> 8) << 8) / 100;
    }

    adsr.data.dls.atime = ((u8*)&adsr_ptr->data.dls.atime)[0] | ((u8*)&adsr_ptr->data.dls.atime)[1] << 8 |
                          ((u8*)&adsr_ptr->data.dls.atime)[2] << 16 | ((u8*)&adsr_ptr->data.dls.atime)[3] << 24;
    adsr.data.dls.dtime = ((u8*)&adsr_ptr->data.dls.dtime)[0] | ((u8*)&adsr_ptr->data.dls.dtime)[1] << 8 |
                          ((u8*)&adsr_ptr->data.dls.dtime)[2] << 16 | ((u8*)&adsr_ptr->data.dls.dtime)[3] << 24;

    adsr.data.dls.slevel = (adsr_ptr->data.dls.slevel >> 8) | (adsr_ptr->data.dls.slevel << 8);
    adsr.data.dls.rtime = (adsr_ptr->data.dls.rtime >> 8) | (adsr_ptr->data.dls.rtime << 8);
    ascale = ((u8*)&adsr_ptr->data.dls.ascale)[0] | ((u8*)&adsr_ptr->data.dls.ascale)[1] << 8 |
             ((u8*)&adsr_ptr->data.dls.ascale)[2] << 16 | ((u8*)&adsr_ptr->data.dls.ascale)[3] << 24;
    dscale = ((u8*)&adsr_ptr->data.dls.dscale)[0] | ((u8*)&adsr_ptr->data.dls.dscale)[1] << 8 |
             ((u8*)&adsr_ptr->data.dls.dscale)[2] << 16 | ((u8*)&adsr_ptr->data.dls.dscale)[3] << 24;

    if (ascale != (s32)0x80000000) {
        adsr.data.dls.atime += (s32)((FLT_EPSILON * svoice->orgVolume) * (f32)ascale);
    }
    if (dscale != (s32)0x80000000) {
        adsr.data.dls.dtime += (s32)((0.0078125f * svoice->orgNote) * (f32)dscale);
    }

    svoice->pitchADSR.mode = 1;
    svoice->pitchADSR.data.dls.aMode = 0;
    svoice->pitchADSR.data.dls.aTime = AdsrConvertTimeCents(adsr.data.dls.atime);
    svoice->pitchADSR.data.dls.dTime = AdsrConvertTimeCents(adsr.data.dls.dtime);
    if ((sl = (adsr.data.dls.slevel >> 2)) > 0x3ff) {
        sl = 0x3ff;
    }

    svoice->pitchADSR.data.dls.sLevel = (u16)(193 - DspScale2IndexTab[sl]);
    svoice->pitchADSR.data.dls.rTime = adsr.data.dls.rtime;
    AdsrSetup(&svoice->pitchADSR);
    svoice->cFlags |= 0x20000000000ULL;
}

void DoPanningSetup(SYNTH_VOICE* svoice, MSTEP* cstep, u8 pi) {
    s32 width;
    s8 mstime;
    width = (u16)(cstep->para[0] >> 16);
    svoice->panTime[pi] = width;
    SndConvertMs(&svoice->panTime[pi]);
    mstime = (s8)(cstep->para[1]);
    svoice->panning[pi] = ((u8)(cstep->para[0] >> 8)) << 16;
    svoice->panTarget[pi] = svoice->panning[pi] + mstime * 0x10000;
    if (svoice->panTime[pi] != 0) {
        svoice->panDelta[pi] = (s32)(mstime << 16) / width;
    } else {
        svoice->panDelta[pi] = (s32)(mstime << 16);
    }

    svoice->cFlags |= 0x200000000000ULL;
}

u32 TranslateVolume(u32 volume, u16 curve) {
    u8* ptr;
    u32 vlow;
    u32 vhigh;
    s32 d;

    if (curve != 0xFFFF) {
        if ((ptr = (u8*)DataGetCurve(curve))) {
            vhigh = (volume >> 16) & 0xFFFF;
            vlow = volume & 0xFFFF;

            if (vhigh < 0x7f) {
                d = vlow * (ptr[vhigh + 1] - ptr[vhigh]);
                volume = d + (ptr[vhigh] << 16);
            } else {
                volume = ptr[vhigh] << 16;
            }
        }
    }

    return volume;
}

void DoEnvelopeCalculation(SYNTH_VOICE* svoice, MSTEP* cstep, s32 start_vol) {
    u32 tvol;
    u32 time;
    s32 mstime;
    u16 curve;

    time = (u16)(cstep->para[1] >> 16);

    if ((u8)(cstep->para[1] >> 8) & 1) {
        SndConvertMs(&time);
    } else {
        SndConvertTicks(&time, svoice);
    }

    mstime = SndConvert2Ms(time);
    if (mstime == 0) {
        mstime = 1;
    }

    tvol = (svoice->volume * (u8)(cstep->para[0] >> 8) >> 7);
    tvol += (u8)(cstep->para[0] >> 16) << 16;

    if (tvol > 0x7f0000) {
        tvol = 0x7f0000;
    }

    curve = (u16)(u8)(cstep->para[0] >> 0x18);
    curve |= (((u16)(u8)cstep->para[1]) << 8);
    tvol = TranslateVolume(tvol, curve);
    svoice->envTarget = tvol;
    svoice->envCurrent = start_vol;
    svoice->envDelta = (s32)(tvol - start_vol) / mstime;
    svoice->volume = start_vol;
    svoice->cFlags |= 0x8000;
}

static u32 McmdSetKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->curNote = (u8)(cstep->para[0] >> 8) & 0x7f;
    svoice->curDetune = (s8)(cstep->para[0] >> 0x10);
    if (VoiceIsLastStarted(svoice) != 0) {
        InpSetMidiLastNote(svoice->midi, svoice->midiSet, (u8)svoice->curNote);
    }
    cstep->para[0] = 4;
    return McmdWait(svoice, cstep);
}

void McmdRandomKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u8 k1;
    u8 k2;
    u8 t;
    s32 i1;
    s32 i2;
    u8 detune;

    if (!(u8)(cstep->para[1] >> 8)) {
        k1 = (u8)(cstep->para[0] >> 8);
        k2 = (u8)(cstep->para[0] >> 24);
        if (k1 > k2) {
            t = k1;
            k1 = k2;
            k2 = t;
        }
    } else {
        i1 = svoice->curNote - (u8)(cstep->para[0] >> 8);
        i2 = svoice->curNote + (u8)(cstep->para[0] >> 24);

        k1 = i1 < 0 ? 0 : i1 > 127 ? 127 : i1;
        k2 = i2 < 0 ? 0 : i2 > 127 ? 127 : i2;
    }

    if ((u8)cstep->para[1]) {
        detune = (SndRand() % 201) - 100;
    } else {
        detune = (u8)(cstep->para[0] >> 16);
    }

    cstep->para[0] = ((u8)detune << 16) | 0x19 | ((k1 + SndRand() % ((k2 - k1) + 1)) * 0x100);
    cstep->para[1] = 0;
    McmdSetKey(svoice, cstep);
}

void SelectSource(SYNTH_VOICE* svoice, CTRL_DEST* dest, MSTEP* cstep, u64 tstflag, u32 dirtyFlag) {
    u8 comb;
    s32 scale;

    if (!(svoice->cFlags & tstflag)) {
        comb = 0;
        svoice->cFlags |= tstflag;
    } else {
        comb = cstep->para[1] & 0xFF;
    }
    scale = ((s16)(cstep->para[0] >> 16) << 16) / 100;
    if (scale < 0) {
        scale -= ((s8)(cstep->para[1] >> 0x10) << 8) / 100;
    } else {
        scale += ((s8)(cstep->para[1] >> 0x10) << 8) / 100;
    }
    InpAddCtrl(dest, (u8)(cstep->para[0] >> 8), scale, comb, (u8)(cstep->para[1] >> 8) != 0);
    if ((dirtyFlag & 0x80000000u) != 0) {
        InpSetGlobalMIDIDirtyFlag(svoice->midi, svoice->midiSet, dirtyFlag);
    } else {
        svoice->midiDirtyFlags |= dirtyFlag;
    }
}

static void McmdAuxAFXSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    static u64 mask[4] = {0x100000000ULL, 0x200000000ULL, 0x400000000ULL, 0x800000000ULL};
    static u32 dirty[4] = {0x80000001, 0x80000002, 0x80000004, 0x80000008};
    u32 i = (u8)(cstep->para[1] >> 0x18);
    SelectSource(svoice, &InpAuxA[svoice->studio][i], cstep, mask[i], dirty[i]);
}

static void McmdAuxBFXSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    static u64 mask[4] = {0x1000000000ULL, 0x2000000000ULL, 0x4000000000ULL, 0x8000000000ULL};
    static u32 dirty[4] = {0x80000010, 0x80000020, 0x80000040, 0x80000080};
    u32 i = (u8)(cstep->para[1] >> 0x18);
    SelectSource(svoice, &InpAuxB[svoice->studio][i], cstep, mask[i], dirty[i]);
}

void McmdPortamento(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 time;
    svoice->portType = (u8)(cstep->para[0] >> 16);
    time = (u16)(cstep->para[1] >> 16);
    if (((u8)(cstep->para[1] >> 8) & 1)) {
        SndConvertMs(&time);
    } else {
        SndConvertTicks(&time, svoice);
    }

    svoice->portDuration = time;

    switch ((u8)(cstep->para[0] >> 8)) {
    case 0:
        svoice->cFlags &= ~0x400ULL;
        svoice->cFlags |= 0x800;
        if (svoice->midi != 0xFF) {
            InpSetMidiPortState(svoice->midi, svoice->midiSet, 0);
        }
        return;
    case 1:
        if (!(svoice->cFlags & 0x400)) {
            SynthInitPortamento(svoice);
        }
        svoice->cFlags |= 0xC00;
        break;
    }
}

s32 VarGet32(SYNTH_VOICE* svoice, u32 ctrl, u8 index) {
    if (ctrl != 0) {
        return InpGetExCtrl(svoice, index);
    }
    index &= 0x1f;
    return index < 16 ? svoice->local_vars[index] : SynthGlobalVariable[index - 16];
}

s16 VarGet(SYNTH_VOICE* svoice, u32 ctrl, u8 index) {
    return VarGet32(svoice, ctrl, index);
}

void VarSet32(SYNTH_VOICE* svoice, u32 ctrl, u8 index, s32 v) {
    if (ctrl != 0) {
        InpSetExCtrl(svoice, index, v);
        return;
    }
    index &= 0x1f;
    if (index < 16) {
        svoice->local_vars[index] = v;
        return;
    }
    SynthGlobalVariable[index - 16] = v;
}

void VarSet(SYNTH_VOICE* svoice, u32 ctrl, u8 index, s16 v) {
    VarSet32(svoice, ctrl, index, v);
}

void McmdVarCalculation(SYNTH_VOICE* svoice, MSTEP* cstep, u8 op) {
    s16 s1;
    s16 s2;
    s32 t;

    s1 = VarGet(svoice, (u8)(cstep->para[0] >> 24), (u8)cstep->para[1]);
    if (op == 4) {
        s2 = (s16)(cstep->para[1] >> 8);
    } else {
        s2 = VarGet(svoice, (u8)(cstep->para[1] >> 8), (u8)(cstep->para[1] >> 16));
    }
    switch (op) {
    case 4:
    case 0:
        t = (s1 + s2);
        break;
    case 1:
        t = (s1 - s2);
        break;
    case 2:
        t = (s1 * s2);
        break;
    case 3:
        t = s2 != 0 ? (s1 / s2) : 0;
        break;
    }

    VarSet(svoice, (u8)(cstep->para[0] >> 8), (u8)(cstep->para[0] >> 0x10),
           (t < -0x8000 ? -0x8000 : t > 0x7FFF ? 0x7FFF : t));
}

static u32 ExecuteTrap(SYNTH_VOICE* svoice, u8 trapType) {
    if (svoice->trapEventAny != 0 && svoice->trapEventAddr[trapType] != 0) {
        svoice->curAddr = svoice->trapEventCurAddr[trapType];
        svoice->addr = svoice->trapEventAddr[trapType];
        svoice->trapEventAddr[trapType] = 0;
        MacMakeActive(svoice);
        return 1;
    }
    return 0;
}

static u32 HasHWEventTrap(SYNTH_VOICE* svoice) {
    if (svoice->trapEventAny != 0) {
        return svoice->trapEventAddr[1] != 0;
    }
    return 0;
}

static void CheckHWEventTrap(SYNTH_VOICE* svoice) {
    if ((svoice->cFlags & 0x20) == 0 && !HwIsActive(svoice->id & 0xFF)) {
        ExecuteTrap(svoice, 1);
    }
}

u32 MacPostMessage(u32 vid, s32 mesg) {
    SYNTH_VOICE* sv;

    if ((vid = VidGetInternalId(vid)) != (u32)-1 && (sv = &SynthVoice[vid & 0xFF])->mesgNum < 4) {
        ++sv->mesgNum;
        sv->mesgQueue[sv->mesgWrite] = mesg;
        sv->mesgWrite = (sv->mesgWrite + 1) & 3;
        ExecuteTrap(sv, 2);
        return TRUE;
    }
    return FALSE;
}

void McmdSendMessage(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u8 i;
    s32 mesg;
    u16 macro;

    mesg = VarGet32(svoice, 0, (u8)(cstep->para[1] >> 8));

    if (!(u8)(cstep->para[0] >> 8)) {
        macro = (u16)(cstep->para[0] >> 16);
        if (macro != 0xFFFF) {
            for (i = 0; i < SynthInfo.voiceNum; ++i) {
                if (SynthVoice[i].addr != 0 && macro == SynthVoice[i].macroId) {
                    MacPostMessage(SynthVoice[i].vidList->vid, mesg);
                }
            }
        } else if (SynthMessageCallback != 0) {
            SynthMessageCallback(svoice->vidList->vid, mesg);
        }
    } else {
        MacPostMessage(VarGet32(svoice, 0, (u8)cstep->para[1]), mesg);
    }
}

void McmdSetKeyGroup(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 i;
    u8 kg;
    u32 kill;

    svoice->keyGroup = 0;
    kg = (u8)(cstep->para[0] >> 8);
    kill = (u8)(cstep->para[0] >> 0x10) != 0;

    if (kg) {
        for (i = 0; i < SynthInfo.voiceNum; ++i) {
            if (SynthVoice[i].addr != 0 && (SynthVoice[i].cFlags & 0x2) == 0 && kg == SynthVoice[i].keyGroup) {
                if (!kill) {
                    MacSetExternalKeyoff(&SynthVoice[i]);
                } else {
                    VoiceKill(i);
                }
            }
        }
        svoice->keyGroup = kg;
    }
}

static int SendSingleKeyOff(u32 voiceid) {
    u32 i;

    if (voiceid != 0xFFFFFFFF) {
        i = voiceid & 0xFF;
        if (voiceid == SynthVoice[i].id) {
            MacSetExternalKeyoff(&SynthVoice[i]);
            return 0;
        }
    }
    return -1;
}

static u32 McmdWaitMs(SYNTH_VOICE* svoice, MSTEP* cstep) {
    ((u8*)&cstep->para[1])[2] = 1;
    return McmdWait(svoice, cstep);
}

static u32 McmdStop(SYNTH_VOICE* svoice) {
    return McmdEndOfMacro(svoice);
}

static u32 McmdReturn(SYNTH_VOICE* svoice) {
    if (svoice->callStackEntryNum != 0) {
        svoice->addr = svoice->callStack[svoice->callStackIndex].addr;
        svoice->curAddr = svoice->callStack[svoice->callStackIndex].curAddr;
        svoice->callStackIndex = (svoice->callStackIndex - 1) & 3;
        --svoice->callStackEntryNum;
    }
    return 0;
}

static void McmdIfKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* m;
    if (svoice->curNote < (u8)(cstep->para[0] >> 8)) {
        return;
    }
    m = (MSTEP*)DataGetMacro((u16)(cstep->para[0] >> 16));
    if (m != NULL) {
        svoice->addr = m;
        svoice->curAddr = m + (u16)cstep->para[1];
    }
}

static void McmdIfVelocity(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* m;
    if (((svoice->volume >> 16) & 0xFF) < (u8)(cstep->para[0] >> 8)) {
        return;
    }
    m = (MSTEP*)DataGetMacro((u16)(cstep->para[0] >> 16));
    if (m != NULL) {
        svoice->addr = m;
        svoice->curAddr = m + (u16)cstep->para[1];
    }
}

static void McmdIfModulation(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* m;
    if (svoice->midi == 0xFF) {
        return;
    }
    if ((u8)(InpGetModulation(svoice) >> 7) < ((cstep->para[0] >> 8) & 0xFF)) {
        return;
    }
    m = (MSTEP*)DataGetMacro((u16)(cstep->para[0] >> 16));
    if (m != NULL) {
        svoice->addr = m;
        svoice->curAddr = m + (u16)cstep->para[1];
    }
}

static void McmdIfRandom(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* m;
    if ((u8)SndRand() < ((cstep->para[0] >> 8) & 0xFF)) {
        return;
    }
    m = (MSTEP*)DataGetMacro((u16)(cstep->para[0] >> 16));
    if (m != NULL) {
        svoice->addr = m;
        svoice->curAddr = m + (u16)cstep->para[1];
    }
}

static void McmdSendKeyOff(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 voiceid;
    u32 i;

    voiceid = (svoice->orgNote + (u8)(cstep->para[0] >> 8)) << 8;
    voiceid |= ((u16)(cstep->para[0] >> 16)) << 16;
    for (i = 0; i < SynthInfo.voiceNum; ++i) {
        if (SynthVoice[i].id == (voiceid | i)) {
            SendSingleKeyOff(voiceid | i);
        }
    }
}

static void McmdSetPanning(SYNTH_VOICE* svoice, MSTEP* cstep) {
    DoPanningSetup(svoice, cstep, 0);
}

static void McmdSetSurroundPanning(SYNTH_VOICE* svoice, MSTEP* cstep) {
    DoPanningSetup(svoice, cstep, 1);
}

static void McmdScaleVolume(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u16 curve;
    u16 scale;
    scale = (u16)(u8)(cstep->para[0] >> 8);

    if ((u8)(cstep->para[1] >> 8) == 0) {
        svoice->volume = (svoice->volume * scale) >> 7;
    } else {
        svoice->volume = (svoice->orgVolume * scale) >> 7;
    }
    svoice->volume += (u8)(cstep->para[0] >> 16) << 16;
    if (svoice->volume > 0x7f0000) {
        svoice->volume = 0x7f0000;
    }

    curve = (u8)(cstep->para[0] >> 0x18);
    curve |= ((u16)((u8)cstep->para[1]) << 8);

    svoice->volume = TranslateVolume(svoice->volume, curve);
    svoice->cFlags |= 0x100000000000ULL;
}

static void McmdEnvelope(SYNTH_VOICE* svoice, MSTEP* cstep) {
    DoEnvelopeCalculation(svoice, cstep, svoice->volume);
}

static void McmdFadeIn(SYNTH_VOICE* svoice, MSTEP* cstep) {
    DoEnvelopeCalculation(svoice, cstep, 0);
}

static void McmdTrapEvent(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* addr;
    u8 t;

    if ((addr = (MSTEP*)DataGetMacro(cstep->para[0] >> 16)) != NULL) {
        t = (u8)(cstep->para[0] >> 8);
        svoice->trapEventAddr[t] = addr;
        svoice->trapEventCurAddr[t] = addr + (u16)cstep->para[1];
        svoice->trapEventAny = 1;
        if (t == 0 && (svoice->cFlags & 0x10000000008ULL) == 0x10000000008ULL) {
            svoice->cFlags |= 0x40000000000ULL;
        }
    }
}

static void McmdUntrapEvent(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u8 i;

    svoice->trapEventAddr[(u8)(cstep->para[0] >> 8)] = NULL;
    for (i = 0; i < 3; ++i) {
        if (svoice->trapEventAddr[i] != NULL) {
            return;
        }
    }
    svoice->trapEventAny = 0;
}

static void McmdAddPriority(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s16 add;
    s16 prio;

    add = (s16)(cstep->para[0] >> 16);
    prio = svoice->prio + add;
    prio = prio < 0 ? 0 : prio > 0xFF ? 0xFF : prio;
    VoiceSetPriority(svoice, prio);
}

static void McmdGetVID(SYNTH_VOICE* svoice, MSTEP* cstep) {
    if ((u8)(cstep->para[0] >> 0x10) == 0) {
        VarSet32(svoice, 0, (u8)(cstep->para[0] >> 8), svoice->vidList->vid);
    } else {
        VarSet32(svoice, 0, (u8)(cstep->para[0] >> 8), svoice->lastVID);
    }
}

static u32 McmdPitchSweep(SYNTH_VOICE* svoice, MSTEP* cstep, int num) {
    s32 delta;

    svoice->sweepOff[num] = 0;
    svoice->sweepNum[num] = (u8)(cstep->para[0] >> 8);
    svoice->sweepCnt[num] = svoice->sweepNum[num] << 16;
    delta = (s16)(cstep->para[0] >> 16);
    if (delta >= 0) {
        delta = HwFrq2Pitch(delta);
    } else {
        delta = -(s32)HwFrq2Pitch(-delta);
    }
    svoice->sweepAdd[num] = delta << 16;
    cstep->para[0] = 0;
    return McmdWait(svoice, cstep);
}

static u32 McmdGoto(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* macAddr;

    if ((macAddr = (MSTEP*)DataGetMacro((u16)(cstep->para[0] >> 16))) != NULL) {
        svoice->addr = macAddr;
        svoice->curAddr = macAddr + (u16)cstep->para[1];
        return 0;
    }
    return McmdEndOfMacro(svoice);
}

static u32 McmdGosub(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* addr;
    if ((addr = (MSTEP*)DataGetMacro((u16)(cstep->para[0] >> 0x10))) != 0) {
        svoice->callStackIndex = (svoice->callStackIndex + 1) & 3;
        svoice->callStack[svoice->callStackIndex].addr = svoice->addr;
        svoice->callStack[svoice->callStackIndex].curAddr = svoice->curAddr;
        if (++svoice->callStackEntryNum > 4) {
            svoice->callStackEntryNum = 4;
        }
        svoice->addr = addr;
        svoice->curAddr = addr + (u16)cstep->para[1];
        return 0;
    }
    return McmdEndOfMacro(svoice);
}

static void McmdAddAgeCounter(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s16 step;
    s32 age;

    step = cstep->para[0] >> 16;
    age = (svoice->age >> 15) + step;
    if (age < 0) {
        svoice->age = 0;
    } else if (age > 0xFFFF) {
        svoice->age = 0x7FFF8000;
    } else {
        svoice->age = age << 15;
    }

    HwSetPriority(svoice->id & 0xFF, ((u32)svoice->prio << 24) | (svoice->age >> 15));
}

static void McmdSetAgeCounter(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->age = (u32)((u16)(cstep->para[0] >> 16)) << 15;
    HwSetPriority(svoice->id & 0xFF, ((u32)svoice->prio << 24) | (svoice->age >> 15));
}

static void McmdSetAgeCounterSpeed(SYNTH_VOICE* svoice, MSTEP* cstep) {
    if (cstep->para[1] != 0) {
        svoice->ageSpeed = (svoice->age >> 8) / cstep->para[1];
    } else {
        svoice->ageSpeed = 0;
    }
}

static void McmdSetAgeCounterByVolume(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 age;

    age = (((u8)(svoice->volume >> 16) * (u16)cstep->para[1]) >> 7) + (u16)(cstep->para[0] >> 16);
    svoice->age = age > 0xEA60 ? 0x75300000 : age << 15;
    HwSetPriority(svoice->id & 0xFF, ((u32)svoice->prio << 24) | (svoice->age >> 15));
}

static void McmdSetPriority(SYNTH_VOICE* svoice, MSTEP* cstep) {
    VoiceSetPriority(svoice, (u8)(cstep->para[0] >> 8));
}

static void McmdSendFlag(MSTEP* cstep) {
    SynthGlobalVariable[(u8)(cstep->para[0] >> 8)] = (u8)(cstep->para[0] >> 16);
}

static void McmdSetPitchWheelRange(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->pbLowerKeyRange = (u8)(cstep->para[0] >> 16);
    svoice->pbUpperKeyRange = (u8)(cstep->para[0] >> 8);
}

static u32 McmdAddKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    if ((u8)(cstep->para[0] >> 0x18) == 0) {
        svoice->curNote += (s8)(u8)(cstep->para[0] >> 8);
    } else {
        svoice->curNote = (u16)svoice->orgNote + (s16)(s8)(u8)(cstep->para[0] >> 8);
    }

    svoice->curNote = (s16)svoice->curNote < 0 ? 0 : svoice->curNote > 0x7f ? 0x7f : svoice->curNote;
    svoice->curDetune = (s8)(cstep->para[0] >> 0x10);

    if (VoiceIsLastStarted(svoice) != 0) {
        InpSetMidiLastNote(svoice->midi, svoice->midiSet, (u8)svoice->curNote);
    }
    cstep->para[0] = 4;
    return McmdWait(svoice, cstep);
}

static u32 McmdLastKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->curNote = svoice->lastNote + (s8)(u8)(cstep->para[0] >> 8);
    svoice->curNote = (s16)svoice->curNote < 0 ? 0 : svoice->curNote > 0x7f ? 0x7f : svoice->curNote;
    svoice->curDetune = (s8)(cstep->para[0] >> 16);

    if (svoice->midi != 0xFF) {
        InpSetMidiLastNote(svoice->midi, svoice->midiSet, (u8)svoice->curNote);
    }

    cstep->para[0] = 4;
    return McmdWait(svoice, cstep);
}

static void McmdStopSample(SYNTH_VOICE* svoice) {
    HwRelease(svoice->id & 0xFF);
}

static void McmdKeyOff(SYNTH_VOICE* svoice) {
    svoice->cFlags |= 0x80ULL;
    SynthKeyStateUpdate(svoice);
}

static void McmdSetMod2Vibrato(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->vibModAddScale = ((s8)(cstep->para[0] >> 8) << 8);
    if (svoice->vibModAddScale >= 0) {
        svoice->vibModAddScale += ((s16)(s8)(cstep->para[0] >> 16) << 8) / 100;
    } else {
        svoice->vibModAddScale -= ((s16)(s8)(cstep->para[0] >> 16) << 8) / 100;
    }
}

static void McmdSetupLFO(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 time;
    u32 phase;
    u8 n;

    n = (u8)(cstep->para[0] >> 8);
    time = cstep->para[0] >> 16;
    SndConvertMs(&time);
    if (svoice->lfo[n].period != 0) {
        phase = (u16)cstep->para[1];
        SndConvertMs(&phase);
        svoice->lfo[n].time = phase;
    }
    svoice->lfo[n].period = time;
}

static void McmdSetPitch(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->playFrq = cstep->para[0] >> 8;
    svoice->playFrq |= (u8)cstep->para[1];

    if (svoice->sInfo != 0xFFFFFFFF) {
        DoSetPitch(svoice);
    }
}

static void McmdSetPianoPanning(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s32 delta;
    s32 scale;

    delta = (svoice->curNote << 16) - ((u8)(cstep->para[0] >> 16) << 16);
    scale = (s8)(u8)(cstep->para[0] >> 8);
    delta = (delta * scale) >> 7;
    delta += (u8)(cstep->para[0] >> 24) << 16;
    delta = delta < 0 ? 0 : delta > 0x7f0000 ? 0x7f0000 : delta;
    svoice->panTarget[0] = delta;
    svoice->panning[0] = delta;
}

static void McmdScaleVolumeDLS(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u16 scale;

    scale = (u16)(cstep->para[0] >> 8);
    if ((cstep->para[0] >> 24) == 0) {
        svoice->volume = ((svoice->volume >> 5) * scale) >> 7;
    } else {
        svoice->volume = ((svoice->orgVolume >> 5) * scale) >> 7;
    }

    if (svoice->volume > 0x7f0000) {
        svoice->volume = 0x7f0000;
    }

    svoice->cFlags |= 0x100000000000ULL;
}

static void McmdSetPitchbendAfterKeyOff(SYNTH_VOICE* svoice) {
    svoice->cFlags |= 0x10000ULL;
}

static void McmdScaleReverb(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->revVolScale = (u8)(cstep->para[0] >> 8);
    svoice->revVolOffset = (u8)(cstep->para[0] >> 16);
}

static void McmdVolumeSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpVolume, cstep, 0x00080000ULL, 0x0001u);
}

static void McmdPanningSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPanning, cstep, 0x00100000ULL, 0x0002u);
}

static void McmdPitchWheelSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPitchBend, cstep, 0x00200000ULL, 0x0008u);
}

static void McmdModWheelSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpModulation, cstep, 0x00400000ULL, 0x0020u);
}

static void McmdPedalSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPedal, cstep, 0x02000000ULL, 0x0040u);
}

static void McmdPortamentoSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPortamento, cstep, 0x01000000ULL, 0x0080u);
}

static void McmdReverbSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpReverb, cstep, 0x00800000ULL, 0x0200u);
}

static void McmdSurroundPanningSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpSurroundPanning, cstep, 0x04000000ULL, 0x0004u);
}

static void McmdDopplerSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpDoppler, cstep, 0x08000000ULL, 0x0010u);
}

static void McmdTremoloSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpTremolo, cstep, 0x10000000ULL, 0x1000u);
}

static void McmdSetVarImmediate(SYNTH_VOICE* svoice, MSTEP* cstep) {
    VarSet(svoice, (u8)(cstep->para[0] >> 8), (u8)(cstep->para[0] >> 16), (s16)cstep->para[1]);
}

static void McmdIfVarCompare(SYNTH_VOICE* svoice, MSTEP* cstep, u8 cmp) {
    s32 a;
    s32 b;
    u8 result;

    a = VarGet32(svoice, (u8)(cstep->para[0] >> 8), (u8)(cstep->para[0] >> 0x10));
    b = VarGet32(svoice, (u8)(cstep->para[0] >> 0x18), (u8)cstep->para[1]);
    switch (cmp) {
    case 0:
        result = a == b;
        break;
    case 1:
        result = a < b;
        break;
    }
    if ((u8)(cstep->para[1] >> 8) != 0) {
        result = !result;
    }
    if (result != 0) {
        svoice->curAddr = svoice->addr + (u16)(cstep->para[1] >> 0x10);
    }
}

static void McmdGetMessage(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s32 mesg;

    mesg = 0;
    if (svoice->mesgNum != 0) {
        mesg = svoice->mesgQueue[svoice->mesgRead];
        svoice->mesgRead = (svoice->mesgRead + 1) & 3;
        svoice->mesgNum -= 1;
    }
    VarSet32(svoice, 0, (u8)(cstep->para[0] >> 8), mesg);
}

static void McmdModeSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->volTable = (u8)(cstep->para[0] >> 8) ? 1 : 0;
    svoice->itdMode = (u8)(cstep->para[0] >> 16) ? 0 : 1;
}

static void McmdSRCModeSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    HwSetSRCType(svoice->id & 0xFF, (u8)(cstep->para[0] >> 8));
    HwSetPolyPhaseFilter(svoice->id & 0xFF, (u8)(cstep->para[0] >> 16));
    svoice->cFlags |= 0x80000000000ULL;
}

static void McmdSetupTremolo(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->treScale = (u16)(cstep->para[0] >> 8);
    svoice->treModAddScale = (u16)cstep->para[1];
    svoice->treCurScale = 1.0f;
}

void MacHandleActive(SYNTH_VOICE* svoice) {
    static MSTEP cstep;
    u8 i;
    u8 lastNote;
    u32 ex;
    CHANNEL_DEFAULTS* channelDefaults;

    if (svoice->cFlags & 3) {
        if (svoice->cFlags & 1) {
            svoice->cFlags &= ~1ULL;
            HwBreak(svoice->id & 0xFF);
        }

        svoice->panning[0] = svoice->panTarget[0] = (u32)(svoice->setup_pan) << 16;
        svoice->panning[1] = svoice->panTarget[1] = 0;
        svoice->volume = (u32)(svoice->setup_vol) << 16;
        svoice->volTable = 0;
        svoice->orgVolume = svoice->volume;
        svoice->midi = svoice->setup_midi;
        svoice->midiSet = svoice->setup_midiSet;
        svoice->section = svoice->setup_section;
        svoice->track = svoice->setup_track;
        svoice->itdMode = svoice->setup_itdMode;
        svoice->keyGroup = 0;
        svoice->vibModAddScale = 0;
        svoice->treScale = 0;
        InpInit(svoice);
        if ((lastNote = InpGetMidiLastNote(svoice->midi, svoice->midiSet)) != 0xFF) {
            svoice->lastNote = lastNote;
        } else {
            svoice->lastNote = svoice->orgNote;
        }

        InpSetMidiLastNote(svoice->midi, svoice->midiSet, svoice->orgNote);
        VoiceSetLastStarted(svoice);
        svoice->vGroup = svoice->setup_vGroup;
        svoice->studio = svoice->setup_studio;
        svoice->portTime = 0;
        svoice->portDuration = 100;
        svoice->portType = 0;
        channelDefaults = InpGetChannelDefaults(svoice->midi, svoice->midiSet);
        svoice->pbLowerKeyRange = channelDefaults->pbRange;
        svoice->pbUpperKeyRange = channelDefaults->pbRange;
        svoice->revVolScale = 128;
        svoice->revVolOffset = 0;
        svoice->loop = 0;
        svoice->sweepNum[0] = 0;
        svoice->sweepNum[1] = 0;
        svoice->sweepOff[0] = 0;
        svoice->sweepOff[1] = 0;
        svoice->lfo[0].period = 0;
        svoice->lfo[0].value = 0;
        svoice->lfo[0].lastValue = 0x7fff;
        svoice->lfo[1].period = 0;
        svoice->lfo[1].value = 0;
        svoice->lfo[1].lastValue = 0x7fff;

        for (i = 0; i < 3; ++i) {
            svoice->trapEventAddr[i] = NULL;
        }

        svoice->trapEventAny = 0;
        svoice->sInfo = (u32)-1;
        svoice->playFrq = (u32)-1;
        svoice->pbLast = 0x2000;
        svoice->curOutputVolume = 0;
        svoice->cFlags &= 8;
        svoice->cFlags |= 0x300000000000ULL;
        memset(svoice->local_vars, 0, sizeof(svoice->local_vars));
        svoice->waitTime = MacRealTime;
        svoice->macStartTime = MacRealTime;
        SynthStartSynthJobHandling(svoice);
    }
    DebugMacroSteps = 0;

    do {
        if (++DebugMacroSteps > 32) {
            break;
        }

        cstep.para[0] = svoice->curAddr->para[0];
        cstep.para[1] = svoice->curAddr->para[1];
        ++svoice->curAddr;
        ex = 0;

        switch (cstep.para[0] & 0x7F) {
        case 0x00:
            ex = McmdEndOfMacro(svoice);
            break;
        case 0x01:
            ex = McmdStop(svoice);
            break;
        case 0x02:
            McmdIfKey(svoice, &cstep);
            break;
        case 0x03:
            McmdIfVelocity(svoice, &cstep);
            break;
        case 0x04:
            ex = McmdWait(svoice, &cstep);
            break;
        case 0x05:
            McmdLoop(svoice, &cstep);
            break;
        case 0x06:
            ex = McmdGoto(svoice, &cstep);
            break;
        case 0x07:
            ex = McmdWaitMs(svoice, &cstep);
            break;
        case 0x08:
            McmdPlayMacro(svoice, &cstep);
            break;
        case 0x09:
            McmdSendKeyOff(svoice, &cstep);
            break;
        case 0x0a:
            McmdIfModulation(svoice, &cstep);
            break;
        case 0x0b:
            McmdSetPianoPanning(svoice, &cstep);
            break;
        case 0x0c:
            McmdSetADSR(svoice, &cstep);
            break;
        case 0x0d:
            McmdScaleVolume(svoice, &cstep);
            break;
        case 0x0e:
            McmdSetPanning(svoice, &cstep);
            break;
        case 0x0f:
            McmdEnvelope(svoice, &cstep);
            break;
        case 0x10:
            McmdStartSample(svoice, &cstep);
            break;
        case 0x11:
            McmdStopSample(svoice);
            break;
        case 0x12:
            McmdKeyOff(svoice);
            break;
        case 0x13:
            McmdIfRandom(svoice, &cstep);
            break;
        case 0x14:
            McmdFadeIn(svoice, &cstep);
            break;
        case 0x15:
            McmdSetSurroundPanning(svoice, &cstep);
            break;
        case 0x16:
            McmdSetADSRFromCtrl(svoice, &cstep);
            break;
        case 0x17:
            McmdRandomKey(svoice, &cstep);
            break;
        case 0x18:
            ex = McmdAddKey(svoice, &cstep);
            break;
        case 0x19:
            ex = McmdSetKey(svoice, &cstep);
            break;
        case 0x1a:
            ex = McmdLastKey(svoice, &cstep);
            break;
        case 0x1b:
            McmdPortamento(svoice, &cstep);
            break;
        case 0x1c:
            McmdVibrato(svoice, &cstep);
            break;
        case 0x1d:
            ex = McmdPitchSweep(svoice, &cstep, 0);
            break;
        case 0x1e:
            ex = McmdPitchSweep(svoice, &cstep, 1);
            break;
        case 0x1f:
            McmdSetPitch(svoice, &cstep);
            break;
        case 0x20:
            McmdSetPitchADSR(svoice, &cstep);
            break;
        case 0x21:
            McmdScaleVolumeDLS(svoice, &cstep);
            break;
        case 0x22:
            McmdSetMod2Vibrato(svoice, &cstep);
            break;
        case 0x23:
            McmdSetupTremolo(svoice, &cstep);
            break;
        case 0x24:
            McmdReturn(svoice);
            break;
        case 0x25:
            ex = McmdGosub(svoice, &cstep);
            break;
        case 0x28:
            McmdTrapEvent(svoice, &cstep);
            break;
        case 0x29:
            McmdUntrapEvent(svoice, &cstep);
            break;
        case 0x2a:
            McmdSendMessage(svoice, &cstep);
            break;
        case 0x2b:
            McmdGetMessage(svoice, &cstep);
            break;
        case 0x2c:
            McmdGetVID(svoice, &cstep);
            break;
        case 0x30:
            McmdAddAgeCounter(svoice, &cstep);
            break;
        case 0x31:
            McmdSetAgeCounter(svoice, &cstep);
            break;
        case 0x32:
            McmdSendFlag(&cstep);
            break;
        case 0x33:
            McmdSetPitchWheelRange(svoice, &cstep);
            break;
        case 0x34:
            McmdScaleReverb(svoice, &cstep);
            break;
        case 0x35:
            McmdSetPitchbendAfterKeyOff(svoice);
            break;
        case 0x36:
            McmdSetPriority(svoice, &cstep);
            break;
        case 0x37:
            McmdAddPriority(svoice, &cstep);
            break;
        case 0x38:
            McmdSetAgeCounterSpeed(svoice, &cstep);
            break;
        case 0x39:
            McmdSetAgeCounterByVolume(svoice, &cstep);
            break;
        case 0x40:
            McmdVolumeSelect(svoice, &cstep);
            break;
        case 0x41:
            McmdPanningSelect(svoice, &cstep);
            break;
        case 0x42:
            McmdPitchWheelSelect(svoice, &cstep);
            break;
        case 0x43:
            McmdModWheelSelect(svoice, &cstep);
            break;
        case 0x44:
            McmdPedalSelect(svoice, &cstep);
            break;
        case 0x45:
            McmdPortamentoSelect(svoice, &cstep);
            break;
        case 0x46:
            McmdReverbSelect(svoice, &cstep);
            break;
        case 0x47:
            McmdSurroundPanningSelect(svoice, &cstep);
            break;
        case 0x48:
            McmdDopplerSelect(svoice, &cstep);
            break;
        case 0x49:
            McmdTremoloSelect(svoice, &cstep);
            break;
        case 0x4a:
            SelectSource(svoice, &svoice->inpPreAuxA, &cstep, 0x20000000ULL, 0x0100u);
            break;
        case 0x4b:
            SelectSource(svoice, &svoice->inpPreAuxB, &cstep, 0x40000000ULL, 0x0400u);
            break;
        case 0x4c:
            SelectSource(svoice, &svoice->inpPostAuxB, &cstep, 0x80000000ULL, 0x0800u);
            break;
        case 0x4d:
            McmdAuxAFXSelect(svoice, &cstep);
            break;
        case 0x4e:
            McmdAuxBFXSelect(svoice, &cstep);
            break;
        case 0x50:
            McmdSetupLFO(svoice, &cstep);
            break;
        case 0x58:
            McmdModeSelect(svoice, &cstep);
            break;
        case 0x59:
            McmdSetKeyGroup(svoice, &cstep);
            break;
        case 0x5a:
            McmdSRCModeSelect(svoice, &cstep);
            break;
        case 0x60:
            McmdVarCalculation(svoice, &cstep, 0);
            break;
        case 0x61:
            McmdVarCalculation(svoice, &cstep, 1);
            break;
        case 0x62:
            McmdVarCalculation(svoice, &cstep, 2);
            break;
        case 0x63:
            McmdVarCalculation(svoice, &cstep, 3);
            break;
        case 0x64:
            McmdVarCalculation(svoice, &cstep, 4);
            break;
        case 0x65:
            McmdSetVarImmediate(svoice, &cstep);
            break;
        case 0x70:
            McmdIfVarCompare(svoice, &cstep, 0);
            break;
        case 0x71:
            McmdIfVarCompare(svoice, &cstep, 1);
            break;
        }
    } while (!ex);
}

void MacHandle(u32 deltaTime) {
    SYNTH_VOICE* sv;
    SYNTH_VOICE* nextSv;
    u64 w;

    for (sv = MacTimeQueueRoot; sv != 0 && sv->wait <= MacRealTime;) {
        nextSv = sv->nextTimeQueueMacro;
        w = sv->wait;
        MacMakeActive(sv);
        sv->waitTime = w;
        sv = nextSv;
    }

    for (sv = MacActiveMacroRoot; sv != 0; sv = sv->nextMacActive) {
        if (HasHWEventTrap(sv) != 0) {
            CheckHWEventTrap(sv);
        }
        MacHandleActive(sv);
    }
    MacRealTime += deltaTime;
}

void MacSampleEndNotify(SYNTH_VOICE* sv) {
    if (sv->macState != 1) {
        return;
    }
    MUSY_ASSERT(sv->addr != NULL);
    if (!ExecuteTrap(sv, 1) && (sv->cFlags & 0x40000)) {
        MacMakeActive(sv);
    }
}

void MacSetExternalKeyoff(SYNTH_VOICE* sv) {
    sv->cFlags |= 8;
    if (!sv->addr) {
        return;
    }
    if (!(sv->cFlags & 0x10000000000ULL)) {
        if (!ExecuteTrap(sv, 0) && (sv->cFlags & 0x4)) {
            MacMakeActive(sv);
        }
    } else {
        sv->cFlags |= 0x40000000000ULL;
    }
}

void MacSetPedalState(SYNTH_VOICE* svoice, u32 state) {
    if (state != 0) {
        svoice->cFlags |= 0x10000000000ULL;
    } else {
        if (svoice->addr && (svoice->cFlags & 0x40000000000ULL)) {
            if (!ExecuteTrap(svoice, 0) && (svoice->cFlags & 0x4)) {
                MacMakeActive(svoice);
            }
        }
        svoice->cFlags &= ~(0x10000000000ULL | 0x40000000000ULL);
    }
}

void TimeQueueAdd(SYNTH_VOICE* svoice) {
    SYNTH_VOICE* sv;
    SYNTH_VOICE* lastSv;

    lastSv = 0;
    for (sv = MacTimeQueueRoot; sv != 0 && sv->wait < svoice->wait;) {
        lastSv = sv;
        sv = sv->nextTimeQueueMacro;
    }

    if (sv == 0) {
        if (lastSv == 0) {
            MacTimeQueueRoot = svoice;
            svoice->nextTimeQueueMacro = 0;
            svoice->prevTimeQueueMacro = 0;
        } else {
            lastSv->nextTimeQueueMacro = svoice;
            svoice->prevTimeQueueMacro = lastSv;
            svoice->nextTimeQueueMacro = 0;
        }
    } else {
        svoice->nextTimeQueueMacro = sv;
        if ((svoice->prevTimeQueueMacro = sv->prevTimeQueueMacro)) {
            sv->prevTimeQueueMacro->nextTimeQueueMacro = svoice;
        } else {
            MacTimeQueueRoot = svoice;
        }
        sv->prevTimeQueueMacro = svoice;
    }
}

void UnYieldMacro(SYNTH_VOICE* svoice, u32 disableUpdate) {
    if (svoice->wait != 0) {
        if (svoice->wait != (u64)-1) {
            if (svoice->prevTimeQueueMacro == 0) {
                MacTimeQueueRoot = svoice->nextTimeQueueMacro;
            } else {
                svoice->prevTimeQueueMacro->nextTimeQueueMacro = svoice->nextTimeQueueMacro;
            }

            if (svoice->nextTimeQueueMacro) {
                svoice->nextTimeQueueMacro->prevTimeQueueMacro = svoice->prevTimeQueueMacro;
            }
        }

        if (!disableUpdate) {
            SynthForceLowPrecisionUpdate(svoice);
        }

        svoice->wait = 0;
        svoice->waitTime = MacRealTime;
        svoice->cFlags &= ~0x40004ULL;
    }
}

void MacMakeActive(SYNTH_VOICE* svoice) {
    if (svoice->macState == 0) {
        return;
    }
    MUSY_ASSERT(svoice->addr != NULL);
    UnYieldMacro(svoice, 0);
    if ((svoice->nextMacActive = MacActiveMacroRoot)) {
        MacActiveMacroRoot->prevMacActive = svoice;
    }
    svoice->prevMacActive = 0;
    MacActiveMacroRoot = svoice;
    svoice->macState = 0;
}

void MacMakeInactive(SYNTH_VOICE* svoice, s32 newState) {
    if (svoice->macState == newState) {
        return;
    }
    MUSY_ASSERT(svoice->addr != NULL);

    if (svoice->macState == 0) {
        if (svoice->prevMacActive == 0) {
            MacActiveMacroRoot = svoice->nextMacActive;
        } else {
            svoice->prevMacActive->nextMacActive = svoice->nextMacActive;
        }

        if (svoice->nextMacActive != 0) {
            svoice->nextMacActive->prevMacActive = svoice->prevMacActive;
        }
    }

    if (newState == 2) {
        UnYieldMacro(svoice, 1);
    }
    svoice->macState = newState;
}

u32 MacStart(u16 macid, u8 priority, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi, u8 midiSet,
             u8 section, u16 step, u16 trackid, u8 new_vid, u8 vGroup, u8 studio, u32 itd) {
    u32 voice;
    u32 vid;
    MSTEP* addr;
    SYNTH_VOICE* svoice;
    u16 seqPrio;

    if ((addr = (MSTEP*)DataGetMacro(macid)) != 0) {
        if (!(key & 0x80) && (seqPrio = SeqGetMIDIPriority(midiSet, midi)) != 0xFFFF) {
            priority = (u8)seqPrio;
        }

        if ((voice = VoiceAllocate(priority, maxVoices, allocId, (key & 0x80) ? 1 : 0)) != (u32)-1) {
            svoice = &SynthVoice[voice];
            VidRemoveVoiceReferences(svoice);
            MacMakeInactive(svoice, 2);
            svoice->cFlags = (svoice->cFlags & 0x10) | 2;

            if (HwIsActive(voice)) {
                svoice->cFlags |= 1;
            }

            svoice->wait = 0;

            if ((key & 0x80) != 0) {
                key &= 0x7f;
                svoice->fxFlag = 1;
                InpResetMidiCtrl((u8)voice, 0xff, 1);
                InpResetChannelDefaults((u8)voice, 0xff);
                svoice->setup_midi = (u8)voice;
                svoice->setup_midiSet = 0xff;
                svoice->setup_section = 0;
            } else {
                svoice->fxFlag = 0;
                svoice->setup_midi = midi;
                svoice->setup_midiSet = midiSet;
                svoice->setup_section = section;
            }

            svoice->macroId = macid;
            svoice->allocId = allocId;
            svoice->age = 0x75300000;
            svoice->ageSpeed = 0x400;
            svoice->addr = addr;
            svoice->curAddr = addr + step;
            svoice->orgNote = key;
            svoice->curNote = key;
            svoice->curDetune = 0;
            svoice->setup_vol = vol;
            svoice->setup_pan = panning;
            svoice->setup_track = (u8)trackid;
            svoice->callStackEntryNum = 0;
            svoice->callStackIndex = 0;
            svoice->child = (u32)-1;
            svoice->parent = (u32)-1;
            svoice->lastVID = (u32)-1;
            svoice->setup_vGroup = vGroup;
            svoice->setup_studio = studio;
            svoice->setup_itdMode = itd != 0 ? 0 : 1;
            svoice->mesgNum = svoice->mesgRead = svoice->mesgWrite = 0;
            svoice->id = voice | ((macid << 16) | (key << 8));
            VoiceSetPriority(svoice, priority);

            if ((vid = VidMakeNew(svoice, new_vid)) != (u32)-1) {
                MacMakeActive(svoice);
                return vid;
            }

            if (HwIsActive(voice)) {
                HwBreak(voice);
            }

            VoiceFree(svoice);
        }
    }

    return (u32)-1;
}

void MacInit(void) {
    u32 i;

    MacActiveMacroRoot = 0;
    MacTimeQueueRoot = 0;
    MacRealTime = 0;
    for (i = 0; i < SynthInfo.voiceNum; ++i) {
        SynthVoice[i].addr = 0;
        SynthVoice[i].macState = 2;
        SynthVoice[i].loop = 0;
    }
}

#ifdef __cplusplus
}
#endif
