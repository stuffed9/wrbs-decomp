#include <musyx_internal.h>
#include <string.h>

#ifdef __cplusplus
extern "C" {
#endif

// MusyX macro interpreter: runs the macro steps of a voice, the active and time queue lists of macros.
// Follows the AxioDL MusyX synthmacros.c (via refs/pkmn-colosseum), but this version is older:
// it has no mcmd* wrappers for most commands (they are cases of macHandleActive),
// and the select-source commands share one SelectSource function.

#define FLT_EPSILON 1.19209290e-7F

typedef struct SYNTH_ITD SYNTH_ITD;

static u8 DebugMacroSteps;
static SYNTH_VOICE* macActiveMacroRoot;
static SYNTH_VOICE* macTimeQueueRoot;
static u64 macRealTime;

extern void (*synthMessageCallback)(u32, u32);
extern f32 dspDLSVolTab[129];

void synthForceLowPrecisionUpdate(SYNTH_VOICE* svoice);
void synthStartSynthJobHandling(SYNTH_VOICE* svoice);
void synthInitPortamento(SYNTH_VOICE* svoice);
void synthFXCloneMidiSetup(SYNTH_VOICE* dest, SYNTH_VOICE* src);
void* dataGetMacro(u16 mid);
void* dataGetCurve(u16 cid);
s32 dataGetSample(u16 sid, SAMPLE_INFO* newsmp);
void hwSetADSR(u32 v, void* adsr, u8 mode);
void hwSetSRCType(u32 v, u8 salSRCType);
void hwSetPolyPhaseFilter(u32 v, u8 salCoefSel);
u32 hwFrq2Pitch(u32 frq);
u16 seqGetMIDIPriority(u8 set, u8 channel);
u16 sndRand(void);
void sndConvertMs(u32* time);
void sndConvertTicks(u32* time, SYNTH_VOICE* voice);
u32 sndConvert2Ms(u32 time);

u32 macStart(u16 macid, u8 priority, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi, u8 midiSet,
             u8 section, u16 step, u16 trackid, u8 new_vid, u8 vGroup, u8 studio, u32 itd);
void macHandle(u32 deltaTime);
void macInit(void);
void macSampleEndNotify(SYNTH_VOICE* sv);
void macSetExternalKeyoff(SYNTH_VOICE* sv);
void macSetPedalState(SYNTH_VOICE* svoice, u32 state);
void macMakeActive(SYNTH_VOICE* svoice);
void TimeQueueAdd(SYNTH_VOICE* svoice);
void UnYieldMacro(SYNTH_VOICE* svoice, u32 disableUpdate);
static void DoSetPitch(SYNTH_VOICE* svoice);

static u32 mcmdEndOfMacro(SYNTH_VOICE* svoice) {
    vidRemoveVoiceReferences(svoice);
    voiceFree(svoice);
    return 1;
}

u32 mcmdWait(SYNTH_VOICE* svoice, MSTEP* cstep) {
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
            if (!(svoice->cFlags & 0x20) && !hwIsActive(svoice->id & 0xFF)) {
                return 0;
            }
            svoice->cFlags |= 0x40000;
        } else {
            svoice->cFlags &= ~0x40000ULL;
        }

        if (((u8)(cstep->para[0] >> 0x10)) & 1) {
            ms = sndRand() % ms;
        }

        if (ms != 0xFFFF) {
            if ((w = ((u8)(cstep->para[1] >> 0x8) & 1) != 0)) {
                sndConvertMs(&ms);
            } else {
                sndConvertTicks(&ms, svoice);
            }

            if (w != 0) {
                if ((u8)cstep->para[1] & 1) {
                    svoice->wait = svoice->macStartTime + ms;
                } else {
                    svoice->wait = macRealTime + ms;
                }
            } else {
                if ((u8)cstep->para[1] & 1) {
                    svoice->wait = ms;
                } else {
                    svoice->wait = svoice->waitTime + ms;
                }
            }

            if (!(svoice->wait > macRealTime)) {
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
            macMakeInactive(svoice, 1);
            return 1;
        }
    }

    return 0;
}

void mcmdLoop(SYNTH_VOICE* svoice, MSTEP* cstep) {
    if (svoice->loop == 0) {
        if ((u8)(cstep->para[0] >> 16) & 1) {
            svoice->loop = sndRand() % (u16)(cstep->para[1] >> 16);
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
               !hwIsActive(svoice->id & 0xFF)) {
        svoice->loop = 0;
    } else {
        svoice->curAddr = svoice->addr + ((u16)cstep->para[1]);
    }
}

void mcmdPlayMacro(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s32 key;
    u32 new_child;

    key = ((u32)svoice->orgNote + (s8)(u8)(cstep->para[0] >> 8));
    key = (key < 0) ? 0 : key > 0x7f ? 0x7f : key;

    if (svoice->fxFlag != 0) {
        key |= 0x80;
    }

    svoice->block = 1;
    new_child = macStart((u16)(cstep->para[0] >> 0x10), (u8)(cstep->para[1] >> 0x10), (u8)(cstep->para[1] >> 0x18),
                         svoice->allocId, (u8)key, (u8)(svoice->volume >> 0x10), (u8)(svoice->panning[0] >> 0x10),
                         svoice->midi, svoice->midiSet, svoice->section, (u16)cstep->para[1], (u16)svoice->track, 0,
                         svoice->vGroup, svoice->studio, svoice->itdMode == 0);
    svoice->block = 0;
    if (new_child != 0xFFFFFFFF) {
        svoice->lastVID = synthVoice[(u8)new_child].vidList->vid;
        synthVoice[(u8)new_child].parent = svoice->id;
        if (svoice->child != (u32)-1) {
            synthVoice[(u8)new_child].child = svoice->child;
            synthVoice[(u8)svoice->child].parent = new_child;
        }
        svoice->child = new_child;
        if (svoice->fxFlag != 0) {
            synthFXCloneMidiSetup(&synthVoice[(u8)new_child], svoice);
        }
    } else {
        svoice->lastVID = (u32)-1;
    }
}

void mcmdStartSample(SYNTH_VOICE* svoice, MSTEP* cstep) {
    static SAMPLE_INFO newsmp;
    u16 smp;

    smp = (u16)(cstep->para[0] >> 8);
    if (dataGetSample(smp, &newsmp) != 0) {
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

    hwInitSamplePlayback(svoice->id & 0xFF, smp, &newsmp, (svoice->cFlags & 0x100) == 0,
                         ((u32)svoice->prio << 24) | ((u32)svoice->age >> 15), svoice->id,
                         (svoice->cFlags & 0x80000000000ULL) == 0, svoice->itdMode);

    svoice->sInfo = newsmp.info;
    svoice->unk_124 = (u32)newsmp.addr;

    if (svoice->playFrq != (u32)-1) {
        DoSetPitch(svoice);
    }
    svoice->cFlags |= 0x20;
    synthKeyStateUpdate(svoice);
}

void mcmdVibrato(SYNTH_VOICE* svoice, MSTEP* cstep) {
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
        sndConvertMs(&time);
    } else {
        sndConvertTicks(&time, svoice);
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
        if (key > (oKey = (svoice->sInfo >> 24) & 0xFF)) {
            svoice->curNote = svoice->curDetune = 0;
        } else {
            svoice->curNote = oKey - key;
            svoice->curDetune = ((kf[i] - f) * 100) / (kf[i + 1] - kf[i]);
        }
    }
}

void mcmdSetADSR(SYNTH_VOICE* svoice, MSTEP* cstep) {
    ADSR_INFO adsr;
    ADSR_INFO* adsr_ptr;
    s32 ascale;
    s32 dscale;
    f32 sScale;

    if ((adsr_ptr = (ADSR_INFO*)dataGetCurve((u16)(cstep->para[0] >> 8))) != 0) {
        if (!(u8)(cstep->para[0] >> 24)) {
            adsr.data.linear.atime = adsr_ptr->data.linear.atime >> 8 | adsr_ptr->data.linear.atime << 8;
            adsr.data.linear.dtime = adsr_ptr->data.linear.dtime >> 8 | adsr_ptr->data.linear.dtime << 8;
            adsr.data.linear.slevel = adsr_ptr->data.linear.slevel >> 8 | adsr_ptr->data.linear.slevel << 8;
            adsr.data.linear.rtime = adsr_ptr->data.linear.rtime >> 8 | adsr_ptr->data.linear.rtime << 8;
            hwSetADSR(svoice->id & 0xFF, &adsr, 0);
        } else {
            sScale = dspDLSVolTab[(u16)(adsr_ptr->data.dls.slevel >> 8 | adsr_ptr->data.dls.slevel << 8) >> 5];
            adsr.data.dls.atime = ((u8*)&adsr_ptr->data.dls.atime)[0] | ((u8*)&adsr_ptr->data.dls.atime)[1] << 8 |
                                  ((u8*)&adsr_ptr->data.dls.atime)[2] << 16 |
                                  ((u8*)&adsr_ptr->data.dls.atime)[3] << 24;
            adsr.data.dls.dtime = ((u8*)&adsr_ptr->data.dls.dtime)[0] | ((u8*)&adsr_ptr->data.dls.dtime)[1] << 8 |
                                  ((u8*)&adsr_ptr->data.dls.dtime)[2] << 16 |
                                  ((u8*)&adsr_ptr->data.dls.dtime)[3] << 24;
            adsr.data.dls.slevel = 4096.f * sScale;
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

            hwSetADSR(svoice->id & 0xFF, &adsr, 1);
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

static void mcmdSetADSRFromCtrl(SYNTH_VOICE* svoice, MSTEP* cstep) {
    f32 sScale;
    ADSR_INFO adsr;

    sScale = dspDLSVolTab[inpGetMidiCtrl(cstep->para[0] >> 24, svoice->midi, svoice->midiSet) >> 7];
    adsr.data.dls.atime = midi2TimeTab[inpGetMidiCtrl(cstep->para[0] >> 8, svoice->midi, svoice->midiSet) >> 7];
    adsr.data.dls.dtime = midi2TimeTab[inpGetMidiCtrl(cstep->para[0] >> 16, svoice->midi, svoice->midiSet) >> 7];
    adsr.data.dls.slevel = 193 - dspScale2IndexTab[(u32)(1023.f * sScale)];
    adsr.data.dls.rtime = midi2TimeTab[inpGetMidiCtrl((u8)cstep->para[1], svoice->midi, svoice->midiSet) >> 7];
    adsr.data.dls.ascale = (s32)0x80000000;
    adsr.data.dls.dscale = (s32)0x80000000;
    hwSetADSR((u8)svoice->id, &adsr, 2);
    svoice->cFlags |= 0x100;
}

void mcmdSetPitchADSR(SYNTH_VOICE* svoice, MSTEP* cstep) {
    ADSR_INFO adsr;
    ADSR_INFO* adsr_ptr;
    u32 sl;
    s32 ascale;
    s32 dscale;

    if ((adsr_ptr = (ADSR_INFO*)dataGetCurve((u16)(cstep->para[0] >> 8))) == 0) {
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
    svoice->pitchADSR.data.dls.aTime = adsrConvertTimeCents(adsr.data.dls.atime);
    svoice->pitchADSR.data.dls.dTime = adsrConvertTimeCents(adsr.data.dls.dtime);
    if ((sl = (adsr.data.dls.slevel >> 2)) > 0x3ff) {
        sl = 0x3ff;
    }

    svoice->pitchADSR.data.dls.sLevel = (u16)(193 - dspScale2IndexTab[sl]);
    svoice->pitchADSR.data.dls.rTime = adsr.data.dls.rtime;
    adsrSetup(&svoice->pitchADSR);
    svoice->cFlags |= 0x20000000000ULL;
}

void DoPanningSetup(SYNTH_VOICE* svoice, MSTEP* cstep, u8 pi) {
    s32 width;
    u32 mstime;
    mstime = svoice->panTime[pi] = (u16)(cstep->para[0] >> 16);
    sndConvertMs(&svoice->panTime[pi]);
    width = (s8)cstep->para[1];
    svoice->panning[pi] = ((u8)(cstep->para[0] >> 8)) << 16;
    svoice->panTarget[pi] = svoice->panning[pi] + (width << 16);
    if (svoice->panTime[pi] != 0) {
        svoice->panDelta[pi] = (width << 16) / (s32)mstime;
    } else {
        svoice->panDelta[pi] = width << 16;
    }

    svoice->cFlags |= 0x200000000000ULL;
}

u32 TranslateVolume(u32 volume, u16 curve) {
    u8* ptr;
    u32 vlow;
    u32 vhigh;
    s32 d;

    if (curve != 0xFFFF) {
        if ((ptr = (u8*)dataGetCurve(curve))) {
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
        sndConvertMs(&time);
    } else {
        sndConvertTicks(&time, svoice);
    }

    mstime = sndConvert2Ms(time);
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

static u32 mcmdSetKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->curNote = (u8)(cstep->para[0] >> 8) & 0x7f;
    svoice->curDetune = (s8)(cstep->para[0] >> 0x10);
    if (voiceIsLastStarted(svoice) != 0) {
        inpSetMidiLastNote(svoice->midi, svoice->midiSet, (u8)svoice->curNote);
    }
    cstep->para[0] = 4;
    return mcmdWait(svoice, cstep);
}

void mcmdRandomKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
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
        detune = (sndRand() % 201) - 100;
    } else {
        detune = (u8)(cstep->para[0] >> 16);
    }

    cstep->para[0] = ((u8)detune << 16) | 0x19 | ((k1 + sndRand() % ((k2 - k1) + 1)) * 0x100);
    cstep->para[1] = 0;
    mcmdSetKey(svoice, cstep);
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
    inpAddCtrl(dest, (u8)(cstep->para[0] >> 8), scale, comb, (u8)(cstep->para[1] >> 8) != 0);
    if ((dirtyFlag & 0x80000000u) != 0) {
        inpSetGlobalMIDIDirtyFlag(svoice->midi, svoice->midiSet, dirtyFlag);
    } else {
        svoice->midiDirtyFlags |= dirtyFlag;
    }
}

static void mcmdAuxAFXSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    static u64 mask[4] = {0x100000000ULL, 0x200000000ULL, 0x400000000ULL, 0x800000000ULL};
    static u32 dirty[4] = {0x80000001, 0x80000002, 0x80000004, 0x80000008};
    u32 i = (u8)(cstep->para[1] >> 0x18);
    SelectSource(svoice, &inpAuxA[svoice->studio][i], cstep, mask[i], dirty[i]);
}

static void mcmdAuxBFXSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    static u64 mask[4] = {0x1000000000ULL, 0x2000000000ULL, 0x4000000000ULL, 0x8000000000ULL};
    static u32 dirty[4] = {0x80000010, 0x80000020, 0x80000040, 0x80000080};
    u32 i = (u8)(cstep->para[1] >> 0x18);
    SelectSource(svoice, &inpAuxB[svoice->studio][i], cstep, mask[i], dirty[i]);
}

void mcmdPortamento(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 time;
    svoice->portType = (u8)(cstep->para[0] >> 16);
    time = (u16)(cstep->para[1] >> 16);
    if (((u8)(cstep->para[1] >> 8) & 1)) {
        sndConvertMs(&time);
    } else {
        sndConvertTicks(&time, svoice);
    }

    svoice->portDuration = time;

    switch ((u8)(cstep->para[0] >> 8)) {
    case 0:
        svoice->cFlags &= ~0x400ULL;
        svoice->cFlags |= 0x800;
        if (svoice->midi != 0xFF) {
            inpSetMidiPortState(svoice->midi, svoice->midiSet, 0);
        }
        return;
    case 1:
        if (!(svoice->cFlags & 0x400)) {
            synthInitPortamento(svoice);
        }
        svoice->cFlags |= 0xC00;
        break;
    }
}

s32 varGet32(SYNTH_VOICE* svoice, u32 ctrl, u8 index) {
    if (ctrl != 0) {
        return inpGetExCtrl(svoice, index);
    }
    index &= 0x1f;
    return index < 16 ? svoice->local_vars[index] : synthGlobalVariable[index - 16];
}

s16 varGet(SYNTH_VOICE* svoice, u32 ctrl, u8 index) {
    return varGet32(svoice, ctrl, index);
}

void varSet32(SYNTH_VOICE* svoice, u32 ctrl, u8 index, s32 v) {
    if (ctrl != 0) {
        inpSetExCtrl(svoice, index, v);
        return;
    }
    index &= 0x1f;
    if (index < 16) {
        svoice->local_vars[index] = v;
        return;
    }
    synthGlobalVariable[index - 16] = v;
}

void varSet(SYNTH_VOICE* svoice, u32 ctrl, u8 index, s16 v) {
    varSet32(svoice, ctrl, index, v);
}

void mcmdVarCalculation(SYNTH_VOICE* svoice, MSTEP* cstep, u8 op) {
    s16 s1;
    s16 s2;
    s32 t;

    s1 = varGet(svoice, (u8)(cstep->para[0] >> 24), (u8)cstep->para[1]);
    if (op == 4) {
        s2 = (s16)(cstep->para[1] >> 8);
    } else {
        s2 = varGet(svoice, (u8)(cstep->para[1] >> 8), (u8)(cstep->para[1] >> 16));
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

    varSet(svoice, (u8)(cstep->para[0] >> 8), (u8)(cstep->para[0] >> 0x10),
           (t < -0x8000 ? -0x8000 : t > 0x7FFF ? 0x7FFF : t));
}

static u32 ExecuteTrap(SYNTH_VOICE* svoice, u8 trapType) {
    if (svoice->trapEventAny != 0 && svoice->trapEventAddr[trapType] != 0) {
        svoice->curAddr = svoice->trapEventCurAddr[trapType];
        svoice->addr = svoice->trapEventAddr[trapType];
        svoice->trapEventAddr[trapType] = 0;
        macMakeActive(svoice);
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
    if ((svoice->cFlags & 0x20) == 0 && !hwIsActive(svoice->id & 0xFF)) {
        ExecuteTrap(svoice, 1);
    }
}

u32 macPostMessage(u32 vid, s32 mesg) {
    SYNTH_VOICE* sv;

    if ((vid = vidGetInternalId(vid)) != (u32)-1 && (sv = &synthVoice[vid & 0xFF])->mesgNum < 4) {
        ++sv->mesgNum;
        sv->mesgQueue[sv->mesgWrite] = mesg;
        sv->mesgWrite = (sv->mesgWrite + 1) & 3;
        ExecuteTrap(sv, 2);
        return TRUE;
    }
    return FALSE;
}

void mcmdSendMessage(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u8 i;
    s32 mesg;
    u16 macro;

    mesg = varGet32(svoice, 0, (u8)(cstep->para[1] >> 8));

    if (!(u8)(cstep->para[0] >> 8)) {
        macro = (u16)(cstep->para[0] >> 16);
        if (macro != 0xFFFF) {
            for (i = 0; i < synthInfo.voiceNum; ++i) {
                if (synthVoice[i].addr != 0 && macro == synthVoice[i].macroId) {
                    macPostMessage(synthVoice[i].vidList->vid, mesg);
                }
            }
        } else if (synthMessageCallback != 0) {
            synthMessageCallback(svoice->vidList->vid, mesg);
        }
    } else {
        macPostMessage(varGet32(svoice, 0, (u8)cstep->para[1]), mesg);
    }
}

void mcmdSetKeyGroup(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 i;
    u8 kg;
    u32 kill;

    svoice->keyGroup = 0;
    kg = (u8)(cstep->para[0] >> 8);
    kill = (u8)(cstep->para[0] >> 0x10) != 0;

    if (kg) {
        for (i = 0; i < synthInfo.voiceNum; ++i) {
            if (synthVoice[i].addr != 0 && (synthVoice[i].cFlags & 0x2) == 0 && kg == synthVoice[i].keyGroup) {
                if (!kill) {
                    macSetExternalKeyoff(&synthVoice[i]);
                } else {
                    voiceKill(i);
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
        if (voiceid == synthVoice[i].id) {
            macSetExternalKeyoff(&synthVoice[i]);
            return 0;
        }
    }
    return -1;
}

static u32 mcmdWaitMs(SYNTH_VOICE* svoice, MSTEP* cstep) {
    ((u8*)&cstep->para[1])[2] = 1;
    return mcmdWait(svoice, cstep);
}

static u32 mcmdStop(SYNTH_VOICE* svoice) {
    return mcmdEndOfMacro(svoice);
}

static u32 mcmdReturn(SYNTH_VOICE* svoice) {
    if (svoice->callStackEntryNum != 0) {
        svoice->addr = svoice->callStack[svoice->callStackIndex].addr;
        svoice->curAddr = svoice->callStack[svoice->callStackIndex].curAddr;
        svoice->callStackIndex = (svoice->callStackIndex - 1) & 3;
        --svoice->callStackEntryNum;
    }
    return 0;
}

static void mcmdIfKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* addr;
    if (svoice->curNote < (u8)(cstep->para[0] >> 8)) {
        return;
    }
    if ((addr = (MSTEP*)dataGetMacro((u16)(cstep->para[0] >> 16))) != NULL) {
        svoice->addr = addr;
        svoice->curAddr = addr + (u16)cstep->para[1];
    }
}

static void mcmdIfVelocity(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* addr;
    if ((u8)(svoice->volume >> 16) < (u8)(cstep->para[0] >> 8)) {
        return;
    }
    if ((addr = (MSTEP*)dataGetMacro((u16)(cstep->para[0] >> 16))) != NULL) {
        svoice->addr = addr;
        svoice->curAddr = addr + (u16)cstep->para[1];
    }
}

static void mcmdIfModulation(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* addr;
    u8 mod;
    if (svoice->midi == 0xFF) {
        return;
    }
    mod = inpGetModulation(svoice) >> 7;
    if (mod < (u8)(cstep->para[0] >> 8)) {
        return;
    }
    if ((addr = (MSTEP*)dataGetMacro((u16)(cstep->para[0] >> 16))) != NULL) {
        svoice->addr = addr;
        svoice->curAddr = addr + (u16)cstep->para[1];
    }
}

static void mcmdIfRandom(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* addr;
    if ((u8)sndRand() < (u8)(cstep->para[0] >> 8)) {
        return;
    }
    if ((addr = (MSTEP*)dataGetMacro((u16)(cstep->para[0] >> 16))) != NULL) {
        svoice->addr = addr;
        svoice->curAddr = addr + (u16)cstep->para[1];
    }
}

static void mcmdSendKeyOff(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 voiceid;
    u32 i;

    voiceid = (svoice->orgNote + (u8)(cstep->para[0] >> 8)) << 8;
    voiceid |= ((u16)(cstep->para[0] >> 16)) << 16;
    for (i = 0; i < synthInfo.voiceNum; ++i) {
        if (synthVoice[i].id == (voiceid | i)) {
            SendSingleKeyOff(voiceid | i);
        }
    }
}

static void mcmdSetPanning(SYNTH_VOICE* svoice, MSTEP* cstep) {
    DoPanningSetup(svoice, cstep, 0);
}

static void mcmdSetSurroundPanning(SYNTH_VOICE* svoice, MSTEP* cstep) {
    DoPanningSetup(svoice, cstep, 1);
}

static void mcmdScaleVolume(SYNTH_VOICE* svoice, MSTEP* cstep) {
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

static void mcmdEnvelope(SYNTH_VOICE* svoice, MSTEP* cstep) {
    DoEnvelopeCalculation(svoice, cstep, svoice->volume);
}

static void mcmdFadeIn(SYNTH_VOICE* svoice, MSTEP* cstep) {
    DoEnvelopeCalculation(svoice, cstep, 0);
}

static void mcmdTrapEvent(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* addr;
    u8 t;

    if ((addr = (MSTEP*)dataGetMacro(cstep->para[0] >> 16)) != NULL) {
        t = (u8)(cstep->para[0] >> 8);
        svoice->trapEventAddr[t] = addr;
        svoice->trapEventCurAddr[t] = addr + (u16)cstep->para[1];
        svoice->trapEventAny = 1;
        if (t == 0 && (svoice->cFlags & 0x10000000008ULL) == 0x10000000008ULL) {
            svoice->cFlags |= 0x40000000000ULL;
        }
    }
}

static void mcmdUntrapEvent(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u8 i;

    svoice->trapEventAddr[(u8)(cstep->para[0] >> 8)] = NULL;
    for (i = 0; i < 3; ++i) {
        if (svoice->trapEventAddr[i] != NULL) {
            return;
        }
    }
    svoice->trapEventAny = 0;
}

static void mcmdAddPriority(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s16 add;
    s16 prio;

    add = (u16)(cstep->para[0] >> 16);
    prio = svoice->prio + add;
    prio = prio < 0 ? 0 : prio > 0xFF ? 0xFF : prio;
    voiceSetPriority(svoice, prio);
}

static void mcmdGetVID(SYNTH_VOICE* svoice, MSTEP* cstep) {
    if ((u8)(cstep->para[0] >> 0x10) == 0) {
        varSet32(svoice, 0, (u8)(cstep->para[0] >> 8), svoice->vidList->vid);
    } else {
        varSet32(svoice, 0, (u8)(cstep->para[0] >> 8), svoice->lastVID);
    }
}

static u32 mcmdPitchSweep(SYNTH_VOICE* svoice, MSTEP* cstep, int num) {
    s32 delta;

    svoice->sweepOff[num] = 0;
    svoice->sweepNum[num] = (u8)(cstep->para[0] >> 8);
    svoice->sweepCnt[num] = svoice->sweepNum[num] << 16;
    delta = (s16)(cstep->para[0] >> 16);
    if (delta >= 0) {
        delta = hwFrq2Pitch(delta);
    } else {
        delta = -(s32)hwFrq2Pitch(-delta);
    }
    svoice->sweepAdd[num] = delta << 16;
    cstep->para[0] = 0;
    return mcmdWait(svoice, cstep);
}

static u32 mcmdGoto(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* macAddr;

    if ((macAddr = (MSTEP*)dataGetMacro((u16)(cstep->para[0] >> 16))) != NULL) {
        svoice->addr = macAddr;
        svoice->curAddr = macAddr + (u16)cstep->para[1];
        return 0;
    }
    return mcmdEndOfMacro(svoice);
}

static u32 mcmdGosub(SYNTH_VOICE* svoice, MSTEP* cstep) {
    MSTEP* addr;
    if ((addr = (MSTEP*)dataGetMacro((u16)(cstep->para[0] >> 0x10))) != 0) {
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
    return mcmdEndOfMacro(svoice);
}

static void mcmdAddAgeCounter(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s16 step;
    s32 age;

    step = (u16)(cstep->para[0] >> 16);
    age = (svoice->age >> 15) + step;
    if (age < 0) {
        svoice->age = 0;
    } else if (age > 0xFFFF) {
        svoice->age = 0x7FFF8000;
    } else {
        svoice->age = age << 15;
    }

    hwSetPriority(svoice->id & 0xFF, ((u32)svoice->prio << 24) | (svoice->age >> 15));
}

static void mcmdSetAgeCounter(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->age = (u32)((u16)(cstep->para[0] >> 16)) << 15;
    hwSetPriority(svoice->id & 0xFF, ((u32)svoice->prio << 24) | (svoice->age >> 15));
}

static void mcmdSetAgeCounterSpeed(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 time;
    if ((time = cstep->para[1]) != 0) {
        svoice->ageSpeed = (svoice->age >> 8) / time;
    } else {
        svoice->ageSpeed = 0;
    }
}

static void mcmdSetAgeCounterByVolume(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 age;

    age = (((u8)(svoice->volume >> 16) * (u16)cstep->para[1]) >> 7) + (u16)(cstep->para[0] >> 16);
    svoice->age = age > 0xEA60 ? 0x75300000 : age << 15;
    hwSetPriority(svoice->id & 0xFF, ((u32)svoice->prio << 24) | (svoice->age >> 15));
}

static void mcmdSetPriority(SYNTH_VOICE* svoice, MSTEP* cstep) {
    voiceSetPriority(svoice, (u8)(cstep->para[0] >> 8));
}

static void mcmdSendFlag(MSTEP* cstep) {
    synthGlobalVariable[(u8)(cstep->para[0] >> 8)] = (u8)(cstep->para[0] >> 16);
}

static void mcmdSetPitchWheelRange(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->pbLowerKeyRange = (u8)(cstep->para[0] >> 16);
    svoice->pbUpperKeyRange = (u8)(cstep->para[0] >> 8);
}

static u32 mcmdAddKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    if ((u8)(cstep->para[0] >> 0x18) == 0) {
        svoice->curNote += (s8)(u8)(cstep->para[0] >> 8);
    } else {
        svoice->curNote = (u16)svoice->orgNote + (s16)(s8)(u8)(cstep->para[0] >> 8);
    }

    svoice->curNote = (s16)svoice->curNote < 0 ? 0 : svoice->curNote > 0x7f ? 0x7f : svoice->curNote;
    svoice->curDetune = (s8)(cstep->para[0] >> 0x10);

    if (voiceIsLastStarted(svoice) != 0) {
        inpSetMidiLastNote(svoice->midi, svoice->midiSet, (u8)svoice->curNote);
    }
    cstep->para[0] = 4;
    return mcmdWait(svoice, cstep);
}

static u32 mcmdLastKey(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->curNote = svoice->lastNote + (s8)(u8)(cstep->para[0] >> 8);
    svoice->curNote = (s16)svoice->curNote < 0 ? 0 : svoice->curNote > 0x7f ? 0x7f : svoice->curNote;
    svoice->curDetune = (s8)(cstep->para[0] >> 16);

    if (svoice->midi != 0xFF) {
        inpSetMidiLastNote(svoice->midi, svoice->midiSet, (u8)svoice->curNote);
    }

    cstep->para[0] = 4;
    return mcmdWait(svoice, cstep);
}

static void mcmdStopSample(SYNTH_VOICE* svoice) {
    hwRelease(svoice->id & 0xFF);
}

static void mcmdKeyOff(SYNTH_VOICE* svoice) {
    svoice->cFlags |= 0x80ULL;
    synthKeyStateUpdate(svoice);
}

static void mcmdSetMod2Vibrato(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->vibModAddScale = ((s8)(cstep->para[0] >> 8) << 8);
    if (svoice->vibModAddScale >= 0) {
        svoice->vibModAddScale += ((s16)(s8)(cstep->para[0] >> 16) << 8) / 100;
    } else {
        svoice->vibModAddScale -= ((s16)(s8)(cstep->para[0] >> 16) << 8) / 100;
    }
}

static void mcmdSetupLFO(SYNTH_VOICE* svoice, MSTEP* cstep) {
    u32 time;
    u32 phase;
    u8 n;

    n = (u8)(cstep->para[0] >> 8);
    time = cstep->para[0] >> 16;
    sndConvertMs(&time);
    if (svoice->lfo[n].period != 0) {
        phase = (u16)cstep->para[1];
        sndConvertMs(&phase);
        svoice->lfo[n].time = phase;
    }
    svoice->lfo[n].period = time;
}

static void mcmdSetPitch(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->playFrq = cstep->para[0] >> 8;
    svoice->playFrq |= (u8)cstep->para[1];

    if (svoice->sInfo != 0xFFFFFFFF) {
        DoSetPitch(svoice);
    }
}

static void mcmdSetPianoPanning(SYNTH_VOICE* svoice, MSTEP* cstep) {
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

static void mcmdScaleVolumeDLS(SYNTH_VOICE* svoice, MSTEP* cstep) {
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

static void mcmdSetPitchbendAfterKeyOff(SYNTH_VOICE* svoice) {
    svoice->cFlags |= 0x10000ULL;
}

static void mcmdScaleReverb(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->revVolScale = (u8)(cstep->para[0] >> 8);
    svoice->revVolOffset = (u8)(cstep->para[0] >> 16);
}

static void mcmdVolumeSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpVolume, cstep, 0x00080000ULL, 0x0001u);
}

static void mcmdPanningSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPanning, cstep, 0x00100000ULL, 0x0002u);
}

static void mcmdPitchWheelSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPitchBend, cstep, 0x00200000ULL, 0x0008u);
}

static void mcmdModWheelSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpModulation, cstep, 0x00400000ULL, 0x0020u);
}

static void mcmdPedalSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPedal, cstep, 0x02000000ULL, 0x0040u);
}

static void mcmdPortamentoSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPortamento, cstep, 0x01000000ULL, 0x0080u);
}

static void mcmdReverbSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpReverb, cstep, 0x00800000ULL, 0x0200u);
}

static void mcmdPreAuxASelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPreAuxA, cstep, 0x20000000ULL, 0x0100u);
}

static void mcmdPreAuxBSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPreAuxB, cstep, 0x40000000ULL, 0x0400u);
}

static void mcmdPostAuxBSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpPostAuxB, cstep, 0x80000000ULL, 0x0800u);
}

static void mcmdSurroundPanningSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpSurroundPanning, cstep, 0x04000000ULL, 0x0004u);
}

static void mcmdDopplerSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpDoppler, cstep, 0x08000000ULL, 0x0010u);
}

static void mcmdTremoloSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    SelectSource(svoice, &svoice->inpTremolo, cstep, 0x10000000ULL, 0x1000u);
}

static void mcmdSetVarImmediate(SYNTH_VOICE* svoice, MSTEP* cstep) {
    varSet(svoice, (u8)(cstep->para[0] >> 8), (u8)(cstep->para[0] >> 16), (s16)cstep->para[1]);
}

static void mcmdIfVarCompare(SYNTH_VOICE* svoice, MSTEP* cstep, u8 cmp) {
    s32 a;
    s32 b;
    u8 result;

    a = varGet32(svoice, (u8)(cstep->para[0] >> 8), (u8)(cstep->para[0] >> 0x10));
    b = varGet32(svoice, (u8)(cstep->para[0] >> 0x18), (u8)cstep->para[1]);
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

static void mcmdGetMessage(SYNTH_VOICE* svoice, MSTEP* cstep) {
    s32 mesg;

    mesg = 0;
    if (svoice->mesgNum != 0) {
        mesg = svoice->mesgQueue[svoice->mesgRead];
        svoice->mesgRead = (svoice->mesgRead + 1) & 3;
        svoice->mesgNum -= 1;
    }
    varSet32(svoice, 0, (u8)(cstep->para[0] >> 8), mesg);
}

static void mcmdModeSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->volTable = (u8)(cstep->para[0] >> 8) ? 1 : 0;
    svoice->itdMode = (u8)(cstep->para[0] >> 16) ? 0 : 1;
}

static void mcmdSRCModeSelect(SYNTH_VOICE* svoice, MSTEP* cstep) {
    hwSetSRCType(svoice->id & 0xFF, (u8)(cstep->para[0] >> 8));
    hwSetPolyPhaseFilter(svoice->id & 0xFF, (u8)(cstep->para[0] >> 16));
    svoice->cFlags |= 0x80000000000ULL;
}

static void mcmdSetupTremolo(SYNTH_VOICE* svoice, MSTEP* cstep) {
    svoice->treScale = (u16)(cstep->para[0] >> 8);
    svoice->treModAddScale = (u16)cstep->para[1];
    svoice->treCurScale = 1.0f;
}

void macHandleActive(SYNTH_VOICE* svoice) {
    static MSTEP cstep;
    u8 i;
    u8 lastNote;
    u32 ex;
    CHANNEL_DEFAULTS* channelDefaults;

    if (svoice->cFlags & 3) {
        if (svoice->cFlags & 1) {
            svoice->cFlags &= ~1ULL;
            hwBreak(svoice->id & 0xFF);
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
        inpInit(svoice);
        if ((lastNote = inpGetMidiLastNote(svoice->midi, svoice->midiSet)) != 0xFF) {
            svoice->lastNote = lastNote;
        } else {
            svoice->lastNote = svoice->orgNote;
        }

        inpSetMidiLastNote(svoice->midi, svoice->midiSet, svoice->orgNote);
        voiceSetLastStarted(svoice);
        svoice->vGroup = svoice->setup_vGroup;
        svoice->studio = svoice->setup_studio;
        svoice->portTime = 0;
        svoice->portDuration = 100;
        svoice->portType = 0;
        channelDefaults = inpGetChannelDefaults(svoice->midi, svoice->midiSet);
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
        svoice->waitTime = macRealTime;
        svoice->macStartTime = macRealTime;
        synthStartSynthJobHandling(svoice);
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
            ex = mcmdEndOfMacro(svoice);
            break;
        case 0x01:
            ex = mcmdStop(svoice);
            break;
        case 0x02:
            mcmdIfKey(svoice, &cstep);
            break;
        case 0x03:
            mcmdIfVelocity(svoice, &cstep);
            break;
        case 0x04:
            ex = mcmdWait(svoice, &cstep);
            break;
        case 0x05:
            mcmdLoop(svoice, &cstep);
            break;
        case 0x06:
            ex = mcmdGoto(svoice, &cstep);
            break;
        case 0x07:
            ex = mcmdWaitMs(svoice, &cstep);
            break;
        case 0x08:
            mcmdPlayMacro(svoice, &cstep);
            break;
        case 0x09:
            mcmdSendKeyOff(svoice, &cstep);
            break;
        case 0x0a:
            mcmdIfModulation(svoice, &cstep);
            break;
        case 0x0b:
            mcmdSetPianoPanning(svoice, &cstep);
            break;
        case 0x0c:
            mcmdSetADSR(svoice, &cstep);
            break;
        case 0x0d:
            mcmdScaleVolume(svoice, &cstep);
            break;
        case 0x0e:
            mcmdSetPanning(svoice, &cstep);
            break;
        case 0x0f:
            mcmdEnvelope(svoice, &cstep);
            break;
        case 0x10:
            mcmdStartSample(svoice, &cstep);
            break;
        case 0x11:
            mcmdStopSample(svoice);
            break;
        case 0x12:
            mcmdKeyOff(svoice);
            break;
        case 0x13:
            mcmdIfRandom(svoice, &cstep);
            break;
        case 0x14:
            mcmdFadeIn(svoice, &cstep);
            break;
        case 0x15:
            mcmdSetSurroundPanning(svoice, &cstep);
            break;
        case 0x16:
            mcmdSetADSRFromCtrl(svoice, &cstep);
            break;
        case 0x17:
            mcmdRandomKey(svoice, &cstep);
            break;
        case 0x18:
            ex = mcmdAddKey(svoice, &cstep);
            break;
        case 0x19:
            ex = mcmdSetKey(svoice, &cstep);
            break;
        case 0x1a:
            ex = mcmdLastKey(svoice, &cstep);
            break;
        case 0x1b:
            mcmdPortamento(svoice, &cstep);
            break;
        case 0x1c:
            mcmdVibrato(svoice, &cstep);
            break;
        case 0x1d:
            ex = mcmdPitchSweep(svoice, &cstep, 0);
            break;
        case 0x1e:
            ex = mcmdPitchSweep(svoice, &cstep, 1);
            break;
        case 0x1f:
            mcmdSetPitch(svoice, &cstep);
            break;
        case 0x20:
            mcmdSetPitchADSR(svoice, &cstep);
            break;
        case 0x21:
            mcmdScaleVolumeDLS(svoice, &cstep);
            break;
        case 0x22:
            mcmdSetMod2Vibrato(svoice, &cstep);
            break;
        case 0x23:
            mcmdSetupTremolo(svoice, &cstep);
            break;
        case 0x24:
            mcmdReturn(svoice);
            break;
        case 0x25:
            ex = mcmdGosub(svoice, &cstep);
            break;
        case 0x28:
            mcmdTrapEvent(svoice, &cstep);
            break;
        case 0x29:
            mcmdUntrapEvent(svoice, &cstep);
            break;
        case 0x2a:
            mcmdSendMessage(svoice, &cstep);
            break;
        case 0x2b:
            mcmdGetMessage(svoice, &cstep);
            break;
        case 0x2c:
            mcmdGetVID(svoice, &cstep);
            break;
        case 0x30:
            mcmdAddAgeCounter(svoice, &cstep);
            break;
        case 0x31:
            mcmdSetAgeCounter(svoice, &cstep);
            break;
        case 0x32:
            mcmdSendFlag(&cstep);
            break;
        case 0x33:
            mcmdSetPitchWheelRange(svoice, &cstep);
            break;
        case 0x34:
            mcmdScaleReverb(svoice, &cstep);
            break;
        case 0x35:
            mcmdSetPitchbendAfterKeyOff(svoice);
            break;
        case 0x36:
            mcmdSetPriority(svoice, &cstep);
            break;
        case 0x37:
            mcmdAddPriority(svoice, &cstep);
            break;
        case 0x38:
            mcmdSetAgeCounterSpeed(svoice, &cstep);
            break;
        case 0x39:
            mcmdSetAgeCounterByVolume(svoice, &cstep);
            break;
        case 0x40:
            mcmdVolumeSelect(svoice, &cstep);
            break;
        case 0x41:
            mcmdPanningSelect(svoice, &cstep);
            break;
        case 0x42:
            mcmdPitchWheelSelect(svoice, &cstep);
            break;
        case 0x43:
            mcmdModWheelSelect(svoice, &cstep);
            break;
        case 0x44:
            mcmdPedalSelect(svoice, &cstep);
            break;
        case 0x45:
            mcmdPortamentoSelect(svoice, &cstep);
            break;
        case 0x46:
            mcmdReverbSelect(svoice, &cstep);
            break;
        case 0x47:
            mcmdSurroundPanningSelect(svoice, &cstep);
            break;
        case 0x48:
            mcmdDopplerSelect(svoice, &cstep);
            break;
        case 0x49:
            mcmdTremoloSelect(svoice, &cstep);
            break;
        case 0x4a:
            mcmdPreAuxASelect(svoice, &cstep);
            break;
        case 0x4b:
            mcmdPreAuxBSelect(svoice, &cstep);
            break;
        case 0x4c:
            mcmdPostAuxBSelect(svoice, &cstep);
            break;
        case 0x4d:
            mcmdAuxAFXSelect(svoice, &cstep);
            break;
        case 0x4e:
            mcmdAuxBFXSelect(svoice, &cstep);
            break;
        case 0x50:
            mcmdSetupLFO(svoice, &cstep);
            break;
        case 0x58:
            mcmdModeSelect(svoice, &cstep);
            break;
        case 0x59:
            mcmdSetKeyGroup(svoice, &cstep);
            break;
        case 0x5a:
            mcmdSRCModeSelect(svoice, &cstep);
            break;
        case 0x60:
            mcmdVarCalculation(svoice, &cstep, 0);
            break;
        case 0x61:
            mcmdVarCalculation(svoice, &cstep, 1);
            break;
        case 0x62:
            mcmdVarCalculation(svoice, &cstep, 2);
            break;
        case 0x63:
            mcmdVarCalculation(svoice, &cstep, 3);
            break;
        case 0x64:
            mcmdVarCalculation(svoice, &cstep, 4);
            break;
        case 0x65:
            mcmdSetVarImmediate(svoice, &cstep);
            break;
        case 0x70:
            mcmdIfVarCompare(svoice, &cstep, 0);
            break;
        case 0x71:
            mcmdIfVarCompare(svoice, &cstep, 1);
            break;
        }
    } while (!ex);
}

void macHandle(u32 deltaTime) {
    SYNTH_VOICE* sv;
    SYNTH_VOICE* nextSv;
    u64 w;

    for (sv = macTimeQueueRoot; sv != 0 && sv->wait <= macRealTime;) {
        nextSv = sv->nextTimeQueueMacro;
        w = sv->wait;
        macMakeActive(sv);
        sv->waitTime = w;
        sv = nextSv;
    }

    for (sv = macActiveMacroRoot; sv != 0; sv = sv->nextMacActive) {
        if (HasHWEventTrap(sv) != 0) {
            CheckHWEventTrap(sv);
        }
        macHandleActive(sv);
    }
    macRealTime += deltaTime;
}

void macSampleEndNotify(SYNTH_VOICE* sv) {
    if (sv->macState != 1) {
        return;
    }
    MUSY_ASSERT(sv->addr != NULL);
    if (!ExecuteTrap(sv, 1) && (sv->cFlags & 0x40000)) {
        macMakeActive(sv);
    }
}

void macSetExternalKeyoff(SYNTH_VOICE* sv) {
    sv->cFlags |= 8;
    if (!sv->addr) {
        return;
    }
    if (!(sv->cFlags & 0x10000000000ULL)) {
        if (!ExecuteTrap(sv, 0) && (sv->cFlags & 0x4)) {
            macMakeActive(sv);
        }
    } else {
        sv->cFlags |= 0x40000000000ULL;
    }
}

void macSetPedalState(SYNTH_VOICE* svoice, u32 state) {
    if (state != 0) {
        svoice->cFlags |= 0x10000000000ULL;
    } else {
        if (svoice->addr && (svoice->cFlags & 0x40000000000ULL)) {
            if (!ExecuteTrap(svoice, 0) && (svoice->cFlags & 0x4)) {
                macMakeActive(svoice);
            }
        }
        svoice->cFlags &= ~(0x10000000000ULL | 0x40000000000ULL);
    }
}

void TimeQueueAdd(SYNTH_VOICE* svoice) {
    SYNTH_VOICE* sv;
    SYNTH_VOICE* lastSv;

    lastSv = 0;
    for (sv = macTimeQueueRoot; sv != 0 && sv->wait < svoice->wait;) {
        lastSv = sv;
        sv = sv->nextTimeQueueMacro;
    }

    if (sv == 0) {
        if (lastSv == 0) {
            macTimeQueueRoot = svoice;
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
            macTimeQueueRoot = svoice;
        }
        sv->prevTimeQueueMacro = svoice;
    }
}

void UnYieldMacro(SYNTH_VOICE* svoice, u32 disableUpdate) {
    if (svoice->wait != 0) {
        if (svoice->wait != (u64)-1) {
            if (svoice->prevTimeQueueMacro == 0) {
                macTimeQueueRoot = svoice->nextTimeQueueMacro;
            } else {
                svoice->prevTimeQueueMacro->nextTimeQueueMacro = svoice->nextTimeQueueMacro;
            }

            if (svoice->nextTimeQueueMacro) {
                svoice->nextTimeQueueMacro->prevTimeQueueMacro = svoice->prevTimeQueueMacro;
            }
        }

        if (!disableUpdate) {
            synthForceLowPrecisionUpdate(svoice);
        }

        svoice->wait = 0;
        svoice->waitTime = macRealTime;
        svoice->cFlags &= ~0x40004ULL;
    }
}

void macMakeActive(SYNTH_VOICE* svoice) {
    if (svoice->macState == 0) {
        return;
    }
    MUSY_ASSERT(svoice->addr != NULL);
    UnYieldMacro(svoice, 0);
    if ((svoice->nextMacActive = macActiveMacroRoot)) {
        macActiveMacroRoot->prevMacActive = svoice;
    }
    svoice->prevMacActive = 0;
    macActiveMacroRoot = svoice;
    svoice->macState = 0;
}

void macMakeInactive(SYNTH_VOICE* svoice, s32 newState) {
    if (svoice->macState == newState) {
        return;
    }
    MUSY_ASSERT(svoice->addr != NULL);

    if (svoice->macState == 0) {
        if (svoice->prevMacActive == 0) {
            macActiveMacroRoot = svoice->nextMacActive;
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

u32 macStart(u16 macid, u8 priority, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi, u8 midiSet,
             u8 section, u16 step, u16 trackid, u8 new_vid, u8 vGroup, u8 studio, u32 itd) {
    u32 voice;
    u32 vid;
    MSTEP* addr;
    SYNTH_VOICE* svoice;
    u16 seqPrio;

    if ((addr = (MSTEP*)dataGetMacro(macid)) != 0) {
        if (!(key & 0x80) && (seqPrio = seqGetMIDIPriority(midiSet, midi)) != 0xFFFF) {
            priority = (u8)seqPrio;
        }

        if ((voice = voiceAllocate(priority, maxVoices, allocId, (key & 0x80) ? 1 : 0)) != (u32)-1) {
            svoice = &synthVoice[voice];
            vidRemoveVoiceReferences(svoice);
            macMakeInactive(svoice, 2);
            svoice->cFlags = (svoice->cFlags & 0x10) | 2;

            if (hwIsActive(voice)) {
                svoice->cFlags |= 1;
            }

            svoice->wait = 0;

            if ((key & 0x80) != 0) {
                svoice->fxFlag = 1;
                key &= 0x7f;
                inpResetMidiCtrl((u8)voice, 0xff, 1);
                inpResetChannelDefaults((u8)voice, 0xff);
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
            voiceSetPriority(svoice, priority);

            if ((vid = vidMakeNew(svoice, new_vid)) != (u32)-1) {
                macMakeActive(svoice);
                return vid;
            }

            if (hwIsActive(voice)) {
                hwBreak(voice);
            }

            voiceFree(svoice);
        }
    }

    return (u32)-1;
}

void macInit(void) {
    u32 i;

    macActiveMacroRoot = 0;
    macTimeQueueRoot = 0;
    macRealTime = 0;
    for (i = 0; i < synthInfo.voiceNum; ++i) {
        synthVoice[i].addr = 0;
        synthVoice[i].macState = 2;
        synthVoice[i].loop = 0;
    }
}

#ifdef __cplusplus
}
#endif
