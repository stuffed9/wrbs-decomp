#include <musyx_internal.h>
#include <string.h>

// MusyX is compiled as C++ (musyxD.a's DWARF; it also gives the .sbss order) with C linkage.
#ifdef __cplusplus
extern "C" {
#endif

// MusyX synthesizer core: starting sounds, the voice job queues and the voice handlers, master faders.
// Follows the AxioDL MusyX synth.c (via refs/pkmn-colosseum), but this version is older:
// no check_portamento (the portamento test is inline), no block handling in the voice starters, a different synthHWMessageHandler.

#define SND_ID_ERROR 0xFFFFFFFF
#define SND_USERMUSIC_VOLGROUPS 0xFA
#define SND_USERFX_VOLGROUPS 0xFB
#define SND_USERALL_VOLGROUPS 0xFC
#define SND_MUSIC_VOLGROUPS 0xFD
#define SND_FX_VOLGROUPS 0xFE
#define SND_ALL_VOLGROUPS 0xFF
#define SND_MIDICTRL_VOLUME 0x07
#define SND_MIDICTRL_PANNING 0x0A
#define SND_MIDICTRL_REVERB 0x5B
#define SND_MIDICTRL_PITCHBEND 0x80
#define SND_MIDICTRL_DOPPLER 0x84
#define CLAMP(value, min, max) ((value) > (max) ? (max) : (value) < (min) ? (min) : (value))
#define CLAMP_INV(value, min, max) ((value) < (min) ? (min) : (value) > (max) ? (max) : (value))

typedef struct SYNTH_JOBTAB {
    SYNTH_QUEUE* lowPrecision;
    SYNTH_QUEUE* event;
    SYNTH_QUEUE* zeroOffset;
} SYNTH_JOBTAB;

typedef enum {
    SYNTH_JOBTYPE_LOW = 0,
    SYNTH_JOBTYPE_ZERO = 1,
    SYNTH_JOBTYPE_EVENT = 2,
} SYNTH_JOBTYPE;

typedef struct SYNTHMasterFader {
    f32 volume;      // 0x0
    f32 target;      // 0x4
    f32 start;       // 0x8
    f32 time;        // 0xC
    f32 deltaTime;   // 0x10
    f32 pauseVol;    // 0x14
    f32 pauseTarget; // 0x18
    f32 pauseStart;  // 0x1C
    f32 pauseTime;   // 0x20
    f32 pauseDeltaTime; // 0x24
    u32 seqId;       // 0x28
    u8 seqMode;      // 0x2C
    u8 type;         // 0x2D
} SYNTHMasterFader; // 0x30

// Not declared in a header yet: hardware.c and synthmacros.c.
u8 hwGetTimeOffset(void);
void hwKeyOff(u32 v);
void hwFrameDone(void);
void hwSetMesgCallback(void (*callback)(u32 mesg, u32 voiceID));
u32 macStart(u16 macid, u8 priority, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi, u8 midiSet,
             u8 section, u16 step, u16 trackid, u8 new_vid, u8 vGroup, u8 studio, u32 itd);
void macHandle(u32 deltaTime);
void macInit(void);
void macSampleEndNotify(SYNTH_VOICE* sv);
void macSetExternalKeyoff(SYNTH_VOICE* sv);
void macSetPedalState(SYNTH_VOICE* svoice, u32 state);
u32 sndGetPitch(u8 key, u32 sInfo);
s32 sndPitchUpOne(u16 note);
s16 sndSin(u16 angle);
void sndConvertMs(u32* ms);
void* dataGetLayer(u16 cid, u16* n);
void* dataGetKeymap(u16 cid);
void seqPause(u32 seqId);

static u32 synthTicksPerSecond[9][16];
static SYNTH_JOBTAB synthJobTable[32];
SYNTH_INFO synthInfo;
SYNTHMasterFader synthMasterFader[32];
u8 synthTrackVolume[64];
void* synthAuxAUser[4];
SND_AUX_CALLBACK synthAuxACallback[4];
void* synthAuxBUser[4];
SND_AUX_CALLBACK synthAuxBCallback[4];
s32 synthGlobalVariable[16];
CTRL_DEST inpAuxB[4][4];
CTRL_DEST inpAuxA[4][4];

u8 sndActive;
static u8 synthJobTableIndex;
SYNTH_ITD synthITDDefault[4];
u8 synthAuxBMIDISet[4];
u8 synthAuxBMIDI[4];
u8 synthAuxAMIDISet[4];
u8 synthAuxAMIDI[4];
u32 synthMasterFaderPauseActiveFlags;
u32 synthMasterFaderActiveFlags;
u8 synthHasSurround;
u8 synthIsMono;
SYNTH_VOICE* synthVoice;
void (*synthMessageCallback)(u32, u32);
u8 synthIdleWaitActive;
u64 synthRealTime;

static void synthAddJob(SYNTH_VOICE* svoice, SYNTH_JOBTYPE jobType, u32 deltaTime);

void synthSetBpm(u32 bpm, u8 set, u8 section) {
    if (set == 0xFF) {
        set = 8;
    }
    synthTicksPerSecond[set][section] = ((bpm << 3) * 1536) / 240;
}

u32 synthGetTicksPerSecond(SYNTH_VOICE* svoice) {
    return synthTicksPerSecond[svoice->midiSet == 0xFF ? 8 : svoice->midiSet][svoice->section];
}

void synthInitPortamento(SYNTH_VOICE* svoice) {
    if ((svoice->cFlags & 0x20000) == 0) {
        if (svoice->portType == 1) {
            if ((svoice->cFlags & 0x1000) == 0) {
                svoice->portTime = 0;
            } else {
                svoice->portTime = svoice->portDuration;
            }
        } else {
            svoice->portTime = svoice->portDuration;
        }
        svoice->portCurPitch = svoice->lastNote << 16;
    }
    if (svoice->midi != 0xFF) {
        inpSetMidiPortState(svoice->midi, svoice->midiSet, 1);
    }
}

u32 do_voice_portamento(u8 key, u8 midi, u8 midiSet) {
    u32 i;
    u32 vid;
    u32 id;
    SYNTH_VOICE* sv;
    SYNTH_VOICE* last_sv;

    vid = SND_ID_ERROR;
    for (i = 0, sv = synthVoice; i < synthInfo.voiceNum; ++i, sv++) {
        if (sv->id != SND_ID_ERROR && sv->midi == midi && sv->midiSet == midiSet) {
            if ((sv->cFlags & 0x10) != 0 && (sv->cFlags & 0x10000000008) != 0x8 && hwIsActive(i)) {
                last_sv = sv;
                sv->portCurPitch = (sv->curNote << 16) + ((sv->curDetune << 16) / 100);
                sv->lastNote = sv->curNote;
                sv->curNote = key + ((sv->curNote & 0xFF) - sv->orgNote);
                sv->orgNote = key;
                sv->curDetune = 0;
                sv->portTime = 0;
                sv->cFlags |= 0x20000;
                vidRemoveVoiceReferences(&synthVoice[i]);
                if (vid == SND_ID_ERROR) {
                    sv->child = SND_ID_ERROR;
                    sv->parent = SND_ID_ERROR;
                    vid = vidMakeNew(&synthVoice[i], TRUE);
                    id = sv->id;
                } else {
                    synthVoice[id & 0xFF].child = sv->id;
                    sv->parent = id;
                    id = sv->id;
                    vidMakeNew(&synthVoice[i], FALSE);
                }
            }
        }
    }

    if (vid != SND_ID_ERROR) {
        voiceSetLastStarted(last_sv);
        inpSetMidiLastNote(last_sv->midi, last_sv->midiSet, last_sv->curNote);
    }
    return vid;
}

static u32 CheckPortamento(u8 key, u8 midi, u8 midiSet) {
    u32 vid;

    if (inpGetMidiPortState(midi, midiSet) != 0) {
        vid = do_voice_portamento(key & 0x7F, midi, midiSet);
        if (vid != SND_ID_ERROR) {
            return vid;
        }
    }
    return SND_ID_ERROR;
}

static u32 StartKeymap(u16 keymapID, s16 prio, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi,
                       u8 midiSet, u8 section, u16 step, u16 trackid, u32 vidFlag, u8 vGroup, u8 studio, u32 itd);

static u32 StartLayer(u16 layerID, s16 prio, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi,
                      u8 midiSet, u8 section, u16 step, u16 trackid, u8 vGroup, u8 studio, u32 itd) {
    u16 n;
    u32 vid;
    u32 id;
    u32 new_id;
    MusyxLayer* l;
    s32 p;
    s32 k;
    u8 v;
    u8 mKey;

    vid = SND_ID_ERROR;
    if ((l = (MusyxLayer*)dataGetLayer(layerID, &n)) == NULL) {
        goto end;
    }

    mKey = key & 0x7F;
    for (; n != 0; --n, l++) {
        if (l->id == 0xFFFF || l->keyLow > mKey || l->keyHigh < mKey) {
            continue;
        }

        k = mKey + l->transpose;
        k = CLAMP(k, 0, 127);

        if ((l->id & 0xC000) == 0) {
            new_id = CheckPortamento(k, midi, midiSet);
            if (new_id != SND_ID_ERROR) {
                return new_id;
            }
        }

        if ((l->panning & 0x80) == 0) {
            p = l->panning - 0x40;
            p += panning;
            p = CLAMP_INV(p, 0, 0x7F);
        } else {
            p = 0x80;
        }

        v = (vol * l->volume) / 0x7F;
        prio += l->priorityOffset;
        prio = CLAMP(prio, 0, 0xFF);

        switch (l->id & 0xC000) {
        case 0:
            if (vid == SND_ID_ERROR) {
                id = macStart(l->id, prio, maxVoices, allocId, k | (key & 0x80), v, p, midi, midiSet, section, step,
                              trackid, 0, vGroup, studio, itd);
                if (id != SND_ID_ERROR) {
                    vid = vidMakeRoot(&synthVoice[id & 0xFF]);
                }
            } else {
                new_id = macStart(l->id, prio, maxVoices, allocId, k | (key & 0x80), v, p, midi, midiSet, section,
                                  step, trackid, 0, vGroup, studio, itd);
                if (new_id != SND_ID_ERROR) {
                    synthVoice[id & 0xFF].child = new_id;
                    synthVoice[new_id & 0xFF].parent = id;
                    id = new_id;
                }
            }
            break;
        case 0x4000:
            if (vid == SND_ID_ERROR) {
                id = StartKeymap(l->id, prio, maxVoices, allocId, k | (key & 0x80), v, p, midi, midiSet, section,
                                 step, trackid, 0, vGroup, studio, itd);
                if (id != SND_ID_ERROR) {
                    vid = vidMakeRoot(&synthVoice[id & 0xFF]);
                }
            } else {
                new_id = StartKeymap(l->id, prio, maxVoices, allocId, k | (key & 0x80), v, p, midi, midiSet,
                                     section, step, trackid, 0, vGroup, studio, itd);
                if (new_id != SND_ID_ERROR) {
                    synthVoice[id & 0xFF].child = new_id;
                    synthVoice[new_id & 0xFF].parent = id;
                    id = new_id;
                }
            }
            break;
        }
    }

end:
    return vid;
}

static u32 StartKeymap(u16 keymapID, s16 prio, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi,
                       u8 midiSet, u8 section, u16 step, u16 trackid, u32 vidFlag, u8 vGroup, u8 studio, u32 itd) {
    u8 o;
    MusyxKeymap* keymap;
    s32 p;
    s32 k;
    s32 vid;

    if ((keymap = (MusyxKeymap*)dataGetKeymap(keymapID)) != NULL) {
        o = key & 0x7F;
        if (keymap[o].id != 0xFFFF && (keymap[o].id & 0xC000) != 0x4000) {
            if ((keymap[o].panning & 0x80) == 0) {
                p = keymap[key].panning - 0x40;
                p += panning;
                if (p < 0) {
                    panning = 0;
                } else if (p > 0x7F) {
                    panning = 0x7F;
                } else {
                    panning = p;
                }
            } else {
                panning = 0x80;
            }

            k = (key & 0x7F) + keymap[o].transpose;
            k = CLAMP(k, 0, 127);

            prio += keymap[o].priorityOffset;
            prio = CLAMP(prio, 0, 0xFF);

            if ((keymap[o].id & 0xC000) == 0) {
                if (vidFlag != 0) {
                    vid = CheckPortamento(k, midi, midiSet);
                    if (vid != SND_ID_ERROR) {
                        return vid;
                    }
                }
                return macStart(keymap[o].id, prio, maxVoices, allocId, k | (key & 0x80), vol, panning, midi,
                                midiSet, section, step, trackid, vidFlag, vGroup, studio, itd);
            }

            if (vidFlag != 0) {
                return StartLayer(keymap[o].id, prio, maxVoices, allocId, k | (key & 0x80), vol, panning, midi,
                                  midiSet, section, step, trackid, vGroup, studio, itd);
            }
        }
    }

    return SND_ID_ERROR;
}

u32 synthStartSound(u16 id, u8 prio, u8 max, u8 key, u8 vol, u8 panning, u8 midi, u8 midiSet, u8 section, u16 step,
                    u16 trackid, u8 vGroup, s16 prioOffset, u8 studio, u32 itd) {
    s32 vid;

    prio += prioOffset;
    prio = CLAMP(prio, 0, 0xFF);

    switch (id & 0xC000) {
    case 0:
        vid = CheckPortamento(key, midi, midiSet);
        if (vid != SND_ID_ERROR) {
            return vid;
        }
        return macStart(id, prio, max, id, key, vol, panning, midi, midiSet, section, step, trackid, 1, vGroup,
                        studio, itd);
    case 0x4000:
        return StartKeymap(id, prio, max, id, key, vol, panning, midi, midiSet, section, step, trackid, 1, vGroup,
                           studio, itd);
    case 0x8000:
        return StartLayer(id, prio, max, id, key, vol, panning, midi, midiSet, section, step, trackid, vGroup,
                          studio, itd);
    default:
        return SND_ID_ERROR;
    }
}

static u32 ApplyPortamento(SYNTH_VOICE* svoice, u32 ccents, u32 deltaTime) {
    u32 old_portCurPitch;

    if ((svoice->cFlags & 0x400) != 0 && (int)((svoice->portDuration - svoice->portTime) >> 8) > 0) {
        old_portCurPitch = svoice->portCurPitch;
        svoice->portCurPitch += (int)deltaTime * ((int)(ccents - svoice->portCurPitch) >> 8) /
                                (int)((svoice->portDuration - svoice->portTime) >> 8);
        if ((old_portCurPitch < ccents && svoice->portCurPitch < ccents) ||
            (old_portCurPitch > ccents && svoice->portCurPitch > ccents)) {
            ccents = svoice->portCurPitch;
            svoice->portTime += deltaTime;
        } else {
            svoice->portTime = svoice->portDuration;
        }
    }
    return ccents;
}

static u32 ConvertCents(SYNTH_VOICE* svoice, u32 ccents) {
    u32 curDetune;
    u32 cpitch;

    cpitch = sndGetPitch(ccents / 65536, svoice->sInfo) * 65536;
    if ((curDetune = ccents & 0xFFFF) != 0) {
        cpitch += curDetune * ((sndPitchUpOne(cpitch / 65536) & 0xFFFF) - (cpitch / 65536));
    }
    return cpitch;
}

static void LowPrecisionHandler(u32 i) {
    u32 j;
    s32 pbend;
    u32 ccents;
    u32 cpitch;
    u16 Modulation;
    u32 lowDeltaTime;
    SYNTH_VOICE* sv;
    u32 cntDelta;
    u32 addFactor;
    u16 adsr_start;
    u16 adsr_delta;
    s32 vrange;
    s32 voff;
    sv = &synthVoice[i];
    if (!hwIsActive(i) && sv->addr == NULL) {
        goto end;
    }

    lowDeltaTime = synthRealTime - sv->lastLowCallTime;
    sv->lastLowCallTime = synthRealTime;
    for (j = 0; j < 2; ++j) {
        if (sv->lfo[j].period == 0) {
            continue;
        }
        sv->lfo[j].time += lowDeltaTime;
        sv->lfo[j].value = sndSin((sv->lfo[j].time % sv->lfo[j].period * 16) / (sv->lfo[j].period / 256));
        if (sv->lfo[j].value != sv->lfo[j].lastValue) {
            sv->lfo[j].lastValue = sv->lfo[j].value;
            if (sv->lfoUsedByInput[j]) {
                sv->lfoUsedByInput[j] = 0;
                sv->midiDirtyFlags |= 0x1FFF;
            }
        }
    }

    if ((sv->cFlags & 0x2000) != 0) {
        sv->vibCurTime += lowDeltaTime;
        sv->vibCurOffset = sndSin((sv->vibCurTime % sv->vibPeriod * 16) / (sv->vibPeriod / 256));
    }

    if (sv->sweepNum[0] | sv->sweepNum[1]) {
        cntDelta = (lowDeltaTime << 8) >> 4;
        addFactor = (lowDeltaTime << 4) >> 4;
        for (j = 0; j < 2; ++j) {
            if (sv->sweepNum[j] == 0) {
                continue;
            }
            sv->sweepCnt[j] -= cntDelta;
            if (sv->sweepCnt[j] <= 0) {
                sv->sweepCnt[j] = sv->sweepNum[j] << 16;
                sv->sweepOff[j] = 0;
            } else {
                sv->sweepOff[j] += (sv->sweepAdd[j] >> 12) * addFactor;
            }
        }
    }

    for (j = 0; j < 2; ++j) {
        if (sv->panning[j] == sv->panTarget[j]) {
            continue;
        }
        sv->panTime[j] -= lowDeltaTime;
        if ((s32)sv->panTime[j] <= 0) {
            sv->panning[j] = sv->panTarget[j];
            sv->panTime[j] = 0;
        } else {
            sv->panning[j] = sv->panTarget[j] - (sv->panTime[j] / 256) * sv->panDelta[j];
            sv->panning[j] = CLAMP_INV((s32)sv->panning[j], 0, 0x7F0000u);
        }

        sv->cFlags |= 0x200000000000;
    }

    if ((sv->cFlags & 0x20000000000) != 0 && adsrHandleLowPrecision(&sv->pitchADSR, &adsr_start, &adsr_delta)) {
        sv->cFlags &= ~0x20000000000;
    }

    ccents = sv->curNote * 65536 + (sv->curDetune * 65536) / 100;
    if ((sv->cFlags & 0x10010) != 0) {
        if (sv->midi != 0xFF) {
            pbend = inpGetPitchBend(sv);
            sv->pbLast = pbend;
            goto pbend_adjust;
        }
    } else {
        pbend = sv->pbLast;
    pbend_adjust:
        if (pbend != 0x2000) {
            pbend -= 0x2000;
            if (pbend < 0) {
                ccents += sv->pbLowerKeyRange * pbend * 8;
            } else {
                ccents += sv->pbUpperKeyRange * pbend * 8;
            }
        }
    }

    if ((sv->cFlags & 0x2000) != 0) {
        Modulation = inpGetModulation(sv);
        vrange = sv->vibKeyRange * 256 + (sv->vibCentRange * 256) / 100;
        if (sv->vibModAddScale != 0) {
            vrange += (sv->vibModAddScale * ((Modulation & 0x1FFFF) >> 7)) >> 7;
        }
        if ((sv->cFlags & 0x4000) != 0) {
            voff = (sv->vibCurOffset * ((Modulation & 0x1FFFF) >> 7)) >> 7;
        } else {
            voff = sv->vibCurOffset;
        }
        ccents += (vrange * voff) >> 4;
    }

    if ((sv->cFlags & 0x800) == 0) {
        if (inpGetPortamento(sv) <= 0x1F80) {
            if ((sv->cFlags & 0x400) != 0) {
                sv->cFlags &= ~0x400;
                inpSetMidiPortState(sv->midi, sv->midiSet, 0);
            }
        } else {
            if ((sv->cFlags & 0x400) == 0) {
                synthInitPortamento(sv);
            }
            sv->cFlags |= 0x400;
        }
        sv->cFlags |= 0x1000;
    }

    ccents = ApplyPortamento(sv, ccents, lowDeltaTime);

    if ((sv->cFlags & 0x20000000000) != 0) {
        ccents += sv->pitchADSRRange * (sv->pitchADSR.currentVolume >> 16) >> 7;
    }

    cpitch = ConvertCents(sv, ccents);
    cpitch += sv->sweepOff[0] + sv->sweepOff[1];
    cpitch = ((cpitch >> 16) * inpGetDoppler(sv)) >> 13;
    sv->curPitch = cpitch;

    hwSetPitch(i, cpitch);
    synthAddJob(sv, SYNTH_JOBTYPE_LOW, 0xF00);

end:
    if (sv->timeUsedByInput) {
        sv->timeUsedByInput = 0;
        sv->midiDirtyFlags = 0x1FFF;
    }
}

static void ZeroOffsetHandler(u32 i) {
    SYNTH_VOICE* sv;
    u32 lowDeltaTime;
    u16 Modulation;
    f32 vol;
    f32 auxa;
    f32 auxb;
    f32 f;
    u32 volUpdate;
    f32 lfo;
    f32 scale;
    f32 mscale;
    s32 pan;

    sv = &synthVoice[i];
    if (!hwIsActive(i) && sv->addr == NULL) {
        goto end;
    }

    lowDeltaTime = synthRealTime - sv->lastZeroCallTime;
    sv->lastZeroCallTime = synthRealTime;

    if ((sv->cFlags & 0x8000) != 0) {
        sv->envCurrent += sv->envDelta * (lowDeltaTime >> 8);
        if (sv->envDelta < 0) {
            if ((s32)sv->envTarget >= (s32)sv->envCurrent) {
                sv->envCurrent = sv->envTarget;
                sv->cFlags &= ~0x8000;
            }
        } else if ((s32)sv->envTarget <= (s32)sv->envCurrent) {
            sv->envCurrent = sv->envTarget;
            sv->cFlags &= ~0x8000;
        }
        sv->volume = sv->envCurrent;
        volUpdate = TRUE;
    } else {
        volUpdate = (sv->cFlags & 0x100000000000) != 0;
    }

    sv->cFlags &= ~0x100000000000;

    f = synthMasterFader[sv->vGroup].pauseVol * synthMasterFader[sv->vGroup].volume *
        synthMasterFader[sv->fxFlag ? 22 : 21].volume;

    if (sv->track != 0xFF) {
        vol = (f32)sv->volume * (1.f / (8192.f * 1016.f)) * (f *= (1.f / 127.f) * (f32)synthTrackVolume[sv->track]);
    } else {
        vol = (f32)sv->volume * (1.f / (8192.f * 1016.f)) * f;
    }

    if (f != sv->lastVolFaderScale) {
        sv->lastVolFaderScale = f;
        volUpdate = TRUE;
    }

    if ((sv->treScale | sv->treModAddScale) != 0) {
        Modulation = inpGetModulation(sv);
        lfo = (f32)(8192 - ((8192 - ((s16)inpGetTremolo(sv) - 8192)) >> 1)) * (1.f / 8192.f);
        mscale = 1.f - (f32)Modulation * (4096 - sv->treModAddScale) * 1.490207e-08f;
        scale = (1.f / 4096.f) * ((f32)sv->treScale * mscale);
        if (sv->treCurScale < scale) {
            if ((sv->treCurScale += 0.2f) > scale) {
                sv->treCurScale = scale;
            }
        } else if (sv->treCurScale > scale) {
            if ((sv->treCurScale -= 0.2f) < scale) {
                sv->treCurScale = scale;
            }
        }
        vol *= 1.f - lfo * (1.f - sv->treCurScale);
        volUpdate = TRUE;
    }

    if (synthIsMono == 0) {
        if ((sv->cFlags & 0x200000000000) != 0 || (sv->midiDirtyFlags & 0x6) != 0) {
            sv->cFlags &= ~0x200000000000;
            pan = sv->panning[0] + ((inpGetPanning(sv) - 8192) << 9);
            sv->lastPan = CLAMP_INV(pan, 0, 0x7F0000);

            if (synthHasSurround != 0) {
                if ((sv->lastSPan = sv->panning[1] + (inpGetSurPanning(sv) << 9)) > 0x7F0000) {
                    sv->lastSPan = 0x7F0000;
                }
            } else {
                sv->lastSPan = 0;
            }

            volUpdate = TRUE;
        } else if (synthHasSurround == 0) {
            sv->lastSPan = 0;
        }
    } else {
        sv->lastPan = 0x400000;
        sv->lastSPan = 0;
    }

    if (volUpdate || (sv->midiDirtyFlags & 0xF01) != 0) {
        vol *= 1.f / 16383.f * (f32)inpGetVolume(sv);
        auxa = (f32)sv->revVolOffset * (1.f / 127.f) +
               ((1.f / 16383.f) * (f32)inpGetPreAuxA(sv) +
                (f32)sv->revVolScale * ((1.f / 16383.f) * (vol * (f32)inpGetReverb(sv))) * (1.f / 127.f));
        auxb = (1.f / 16383.f) * (f32)inpGetPreAuxB(sv) + (1.f / 16383.f) * (vol * (f32)inpGetPostAuxB(sv));
        sv->curOutputVolume = (u16)(vol * 32767.f);
        hwSetVolume(i, sv->volTable, vol, sv->lastPan, sv->lastSPan, auxa, auxb);
    }
    if (sv->age != 0) {
        if ((s32)(sv->age -= sv->ageSpeed * lowDeltaTime) < 0) {
            sv->age = 0;
        }
        hwSetPriority(i, sv->prio << 24 | sv->age >> 15);
    }

    synthAddJob(sv, SYNTH_JOBTYPE_ZERO, (5 - hwGetTimeOffset()) * 256);

end:
    if (sv->timeUsedByInput) {
        sv->timeUsedByInput = 0;
        sv->midiDirtyFlags = 0x1FFF;
    }
}

static void EventHandler(u32 i) {
    SYNTH_VOICE* sv;

    sv = &synthVoice[i];
    if (!hwIsActive(i) && sv->addr == NULL) {
        goto end;
    }

    macSetPedalState(sv, inpGetPedal(sv) > 0x1F80);

    if ((sv->cFlags & 0x20) != 0) {
        sv->cFlags &= ~0x20;
        sv->cFlags |= 0x10;
        hwStart(i, sv->studio);
    }

    if ((sv->cFlags & 0x10000000090) == 0x90) {
        sv->cFlags &= ~0x90;
        hwKeyOff(i);
        if ((sv->cFlags & 0x20000000000) != 0 && adsrRelease(&sv->pitchADSR)) {
            sv->cFlags &= ~0x20000000000;
        }
    }

end:
    if (sv->timeUsedByInput) {
        sv->timeUsedByInput = 0;
        sv->midiDirtyFlags = 0x1FFF;
    }
}

static void synthAddJob(SYNTH_VOICE* svoice, SYNTH_JOBTYPE jobType, u32 deltaTime) {
    SYNTH_QUEUE* newJq;
    SYNTH_QUEUE** root;
    u8 jobTabIndex;
    SYNTH_JOBTAB* jobTab;

    jobTabIndex = ((deltaTime / 256) + synthJobTableIndex) & 0x1F;
    jobTab = &synthJobTable[jobTabIndex];

    switch (jobType) {
    case SYNTH_JOBTYPE_LOW:
        newJq = &svoice->lowPrecisionJob;
        if (newJq->jobTabIndex != 0xFF) {
            if (newJq->jobTabIndex == jobTabIndex) {
                return;
            }
            if (newJq->next != NULL) {
                newJq->next->prev = newJq->prev;
            }
            if (newJq->prev != NULL) {
                newJq->prev->next = newJq->next;
            } else {
                synthJobTable[newJq->jobTabIndex].lowPrecision = newJq->next;
            }
        }
        root = &jobTab->lowPrecision;
        break;
    case SYNTH_JOBTYPE_ZERO:
        newJq = &svoice->zeroOffsetJob;
        if (newJq->jobTabIndex != 0xFF) {
            if (newJq->jobTabIndex == jobTabIndex) {
                return;
            }
            if (newJq->next != NULL) {
                newJq->next->prev = newJq->prev;
            }
            if (newJq->prev != NULL) {
                newJq->prev->next = newJq->next;
            } else {
                synthJobTable[newJq->jobTabIndex].zeroOffset = newJq->next;
            }
        }
        root = &jobTab->zeroOffset;
        break;
    case SYNTH_JOBTYPE_EVENT:
        newJq = &svoice->eventJob;
        if (newJq->jobTabIndex != 0xFF) {
            return;
        }
        root = &jobTab->event;
        break;
    default:
        break;
    }

    newJq->jobTabIndex = jobTabIndex;
    if ((newJq->next = *root) != NULL) {
        (*root)->prev = newJq;
    }
    newJq->prev = NULL;
    *root = newJq;
}

void synthStartSynthJobHandling(SYNTH_VOICE* svoice) {
    svoice->lastLowCallTime = synthRealTime;
    svoice->lastZeroCallTime = synthRealTime;
    synthAddJob(svoice, SYNTH_JOBTYPE_LOW, 0);
    synthAddJob(svoice, SYNTH_JOBTYPE_ZERO, 0);
}

void synthForceLowPrecisionUpdate(SYNTH_VOICE* svoice) {
    synthAddJob(svoice, SYNTH_JOBTYPE_LOW, 0);
    synthAddJob(svoice, SYNTH_JOBTYPE_ZERO, 0);
}

void synthKeyStateUpdate(SYNTH_VOICE* svoice) {
    synthAddJob(svoice, SYNTH_JOBTYPE_EVENT, 0);
}

static void HandleJobQueue(SYNTH_QUEUE** queueRoot, void (*handler)(u32)) {
    SYNTH_QUEUE* jq;
    SYNTH_QUEUE* nextJq;

    jq = *queueRoot;
    while (jq != NULL) {
        nextJq = jq->next;
        jq->jobTabIndex = 0xFF;
        handler(jq->voice);
        jq = nextJq;
    }

    *queueRoot = NULL;
}

static void HandleFaderTermination(SYNTHMasterFader* smf) {
    switch (smf->seqMode) {
    case 1:
        seqStop(smf->seqId);
        break;
    case 2:
        seqPause(smf->seqId);
        break;
    case 3:
        seqMute(smf->seqId, 0, 0);
        break;
    }
}

static void HandleVoices(void) {
    SYNTH_JOBTAB* jTab = &synthJobTable[synthJobTableIndex];

    HandleJobQueue(&jTab->lowPrecision, LowPrecisionHandler);
    HandleJobQueue(&jTab->event, EventHandler);
    HandleJobQueue(&jTab->zeroOffset, ZeroOffsetHandler);
    synthJobTableIndex = (synthJobTableIndex + 1) & 0x1F;
}

void synthHandle(u32 deltaTime) {
    u32 i;
    u32 s;
    SYNTHMasterFader* smf;
    u32 testFlag;

    if (synthInfo.numSamples == 0) {
        return;
    }

    macHandle(deltaTime);
    HandleVoices();

    if (hwGetTimeOffset() == 0) {
        if ((synthMasterFaderActiveFlags | synthMasterFaderPauseActiveFlags) != 0) {
            for (i = 0, smf = synthMasterFader, testFlag = 1; i < 32; testFlag <<= 1, ++i, ++smf) {
                if ((synthMasterFaderActiveFlags & testFlag) != 0) {
                    smf->volume = smf->target - smf->time * (smf->target - smf->start);
                    if ((smf->time -= smf->deltaTime) <= 0.f) {
                        smf->volume = smf->target;
                        HandleFaderTermination(smf);
                        if ((synthMasterFaderActiveFlags &= ~testFlag) == 0 && synthMasterFaderPauseActiveFlags == 0) {
                            break;
                        }
                    }
                }

                if ((synthMasterFaderPauseActiveFlags & testFlag) != 0) {
                    // The original writes volume here, not pauseVol (see docs/maybe bugs.md).
                    smf->volume = smf->pauseTarget - smf->pauseTime * (smf->pauseTarget - smf->pauseStart);
                    if ((smf->pauseTime -= smf->pauseDeltaTime) <= 0.f) {
                        smf->pauseVol = smf->pauseTarget;
                        if ((synthMasterFaderPauseActiveFlags &= ~testFlag) == 0 && synthMasterFaderActiveFlags == 0) {
                            break;
                        }
                    }
                }
            }
        }

        for (s = 0; s < 4; ++s) {
            if (synthAuxAMIDI[s] != 0xFF) {
                SND_AUX_INFO info;
                for (i = 0; i < 4; ++i) {
                    info.data.parameterUpdate.para[i] = inpGetAuxA(s, i, synthAuxAMIDI[s], synthAuxAMIDISet[s]);
                }
                synthAuxACallback[s](1, &info, synthAuxAUser[s]);
            }

            if (synthAuxBMIDI[s] != 0xFF) {
                SND_AUX_INFO info;
                for (i = 0; i < 4; ++i) {
                    info.data.parameterUpdate.para[i] = inpGetAuxB(s, i, synthAuxBMIDI[s], synthAuxBMIDISet[s]);
                }
                synthAuxBCallback[s](1, &info, synthAuxBUser[s]);
            }
        }
    }

    hwFrameDone();
    synthRealTime += deltaTime;
}

SND_VOICEID synthFXStart(u16 fid, u8 vol, u8 pan, u8 studio, u32 itd) {
    FX_TAB* fx;
    u32 v;

    v = SND_ID_ERROR;
    if ((fx = dataGetFX(fid)) != NULL) {
        if (vol == 0xFF) {
            vol = fx->volume;
        }

        if (pan == 0xFF) {
            pan = fx->panning;
        }

        v = synthStartSound(fx->macro, fx->priority, fx->maxVoices, fx->key | 0x80, vol, pan, 0xFF, 0xFF, 0, 0, 0xFF,
                            fx->vGroup, 0, studio, itd);
    }

    return v;
}

u32 synthFXSetCtrl(SND_VOICEID vid, u8 ctrl, u8 value) {
    u32 i;
    u32 ret;

    ret = FALSE;
    vid = vidGetInternalId(vid);

    while (vid != SND_ID_ERROR) {
        i = vid & 0xFF;
        if (vid == synthVoice[i].id) {
            if ((synthVoice[i].cFlags & 0x2) != 0) {
                inpSetMidiCtrl(ctrl, i, synthVoice[i].setup_midiSet, value);
            } else {
                inpSetMidiCtrl(ctrl, i, synthVoice[i].midiSet, value);
            }

            vid = synthVoice[i].child;
            ret = TRUE;
        } else {
            return ret;
        }
    }

    return ret;
}

u32 synthFXSetCtrl14(SND_VOICEID vid, u8 ctrl, u16 value) {
    u32 i;
    u32 ret;

    ret = FALSE;
    vid = vidGetInternalId(vid);

    while (vid != SND_ID_ERROR) {
        i = vid & 0xFF;
        if (vid == synthVoice[i].id) {
            if ((synthVoice[i].cFlags & 0x2) != 0) {
                inpSetMidiCtrl14(ctrl, i, synthVoice[i].setup_midiSet, value);
            } else {
                inpSetMidiCtrl14(ctrl, i, synthVoice[i].midiSet, value);
            }

            vid = synthVoice[i].child;
            ret = TRUE;
        } else {
            return ret;
        }
    }

    return ret;
}

void synthFXCloneMidiSetup(SYNTH_VOICE* dest, SYNTH_VOICE* src) {
    inpFXCopyCtrl(SND_MIDICTRL_VOLUME, dest, src);
    inpFXCopyCtrl(SND_MIDICTRL_PANNING, dest, src);
    inpFXCopyCtrl(SND_MIDICTRL_REVERB, dest, src);
    inpFXCopyCtrl(SND_MIDICTRL_PITCHBEND, dest, src);
    inpFXCopyCtrl(SND_MIDICTRL_DOPPLER, dest, src);
}

u32 synthSendKeyOff(SND_VOICEID voiceid) {
    u32 i;
    u32 ret;

    ret = FALSE;

    if (sndActive != 0) {
        voiceid = vidGetInternalId(voiceid);

        while (voiceid != SND_ID_ERROR) {
            i = voiceid & 0xFF;

            if (voiceid == synthVoice[i].id) {
                macSetExternalKeyoff(&synthVoice[i]);
                ret = TRUE;
            }

            voiceid = synthVoice[i].child;
        }
    }

    return ret;
}

static void SetupFader(SYNTHMasterFader* smf, u8 volume, u32 time, u8 seqMode, u32 seqId) {
    smf->seqMode = seqMode;
    smf->seqId = seqId;
    if (time != 0) {
        smf->start = smf->volume;
        smf->target = (f32)volume * (1.f / 127.f);
        smf->time = 1.f;
        smf->deltaTime = 1280.f / (f32)time;
    } else {
        smf->volume = smf->target = (f32)volume * (1.f / 127.f);
        if (smf->seqId != SND_ID_ERROR) {
            HandleFaderTermination(smf);
        }
    }
}

void synthVolume(u8 volume, u16 time, u8 vGroup, u8 seqMode, u32 seqId) {
    u32 ltime;
    u32 i;
    u8 type;
    SYNTHMasterFader* smf;

    if ((ltime = time) != 0) {
        sndConvertMs(&ltime);
    }

    switch (vGroup) {
    case SND_ALL_VOLGROUPS:
        for (smf = synthMasterFader, i = 0; i < 32; ++i, ++smf) {
            if (smf->type == 0 || smf->type == 1) {
                SetupFader(smf, volume, ltime, seqMode, SND_ID_ERROR);
                synthMasterFaderActiveFlags |= 1 << i;
            }
        }
        return;

    case SND_USERALL_VOLGROUPS:
        for (smf = synthMasterFader, i = 0; i < 32; ++i, ++smf) {
            if (smf->type == 2 || smf->type == 3) {
                SetupFader(smf, volume, ltime, seqMode, SND_ID_ERROR);
                synthMasterFaderActiveFlags |= 1 << i;
            }
        }
        return;

    case SND_USERMUSIC_VOLGROUPS:
        type = 2;
        goto setup_type;

    case SND_USERFX_VOLGROUPS:
        type = 3;
        goto setup_type;

    case SND_MUSIC_VOLGROUPS:
        type = 0;
        goto setup_type;

    case SND_FX_VOLGROUPS:
        type = 1;
        goto setup_type;

    setup_type:
        for (smf = synthMasterFader, i = 0; i < 32; ++i, ++smf) {
            if (smf->type == type) {
                SetupFader(smf, volume, ltime, seqMode, SND_ID_ERROR);
                synthMasterFaderActiveFlags |= 1 << i;
            }
        }
        return;

    default:
        SetupFader(&synthMasterFader[vGroup], volume, ltime, seqMode, seqId);
        synthMasterFaderActiveFlags |= 1 << vGroup;
        return;
    }
}

u32 synthIsFadeOutActive(u8 vGroup) {
    if (synthMasterFader[vGroup].type != 4 && (synthMasterFaderActiveFlags & (1 << vGroup)) != 0 &&
        synthMasterFader[vGroup].start > synthMasterFader[vGroup].target) {
        return TRUE;
    }
    return FALSE;
}

void synthSetMusicVolumeType(u8 vGroup, u8 type) {
    if (sndActive) {
        synthMasterFader[vGroup].type = type;
    }
}

static void synthHWMessageHandler(u32 mesg, u32 voiceID) {
    switch (mesg) {
    case 0:
        if (voiceID == synthVoice[voiceID & 0xFF].id) {
            macSampleEndNotify(&synthVoice[voiceID & 0xFF]);
        }
        break;

    case 1:
        voiceKill(voiceID & 0xFF);
        break;
    }
}

static void synthInitJobQueue(void) {
    u8 i;

    for (i = 0; i < 32; ++i) {
        synthJobTable[i].lowPrecision = NULL;
        synthJobTable[i].event = NULL;
        synthJobTable[i].zeroOffset = NULL;
    }

    synthJobTableIndex = 0;
}

void synthInit(u32 mixFrq, u32 numVoices) {
    u32 i;

    synthRealTime = 0;
    synthInfo.mixFrq = mixFrq;
    synthSetBpm(120, 255, 0);
    synthIsMono = 0;
    synthHasSurround = 0;
    synthMessageCallback = NULL;

    synthVoice = (SYNTH_VOICE*)salMalloc(numVoices * sizeof(SYNTH_VOICE));
    MUSY_ASSERT_MSG(synthVoice != NULL, "Fatal: Could not allocate synthesizer voice array.");
    memset(synthVoice, 0, numVoices * sizeof(SYNTH_VOICE));

    for (i = 0; i < numVoices; ++i) {
        synthVoice[i].id = 0xFFFFFFFF;
        synthVoice[i].cFlags = 0;
        synthVoice[i].age = 0;
        synthVoice[i].prio = 0;
        synthVoice[i].midi = 0xFF;
        synthVoice[i].volume = 0;
        synthVoice[i].volTable = 0;
        synthVoice[i].revVolScale = 128;
        synthVoice[i].revVolOffset = 0;
        synthVoice[i].panning[0] = synthVoice[i].panTarget[0] = 0x400000;
        synthVoice[i].panning[1] = synthVoice[i].panTarget[1] = 0;
        synthVoice[i].sweepOff[0] = 0;
        synthVoice[i].sweepOff[1] = 0;
        synthVoice[i].sweepNum[0] = 0;
        synthVoice[i].sweepNum[1] = 0;
        synthVoice[i].block = 0;
        synthVoice[i].vGroup = 23;
        synthVoice[i].keyGroup = 0;
        synthVoice[i].itdMode = 1;
        synthVoice[i].lfo[0].period = 0;
        synthVoice[i].lfo[0].value = 0;
        synthVoice[i].lfo[0].lastValue = 0x7FFF;
        synthVoice[i].lfo[1].period = 0;
        synthVoice[i].lfo[1].value = 0;
        synthVoice[i].lfo[1].lastValue = 0x7FFF;
        synthVoice[i].portTime = 100;
        synthVoice[i].portType = 0;
        synthVoice[i].studio = 0;
        synthVoice[i].lowPrecisionJob.voice = i;
        synthVoice[i].lowPrecisionJob.jobTabIndex = 0xFF;
        synthVoice[i].zeroOffsetJob.voice = i;
        synthVoice[i].zeroOffsetJob.jobTabIndex = 0xFF;
        synthVoice[i].eventJob.voice = i;
        synthVoice[i].eventJob.jobTabIndex = 0xFF;
    }

    for (i = 0; i < 32; ++i) {
        synthMasterFader[i].volume = 0.f;
        synthMasterFader[i].pauseVol = 1.f;
        synthMasterFader[i].type = 4;
    }

    synthMasterFaderActiveFlags = 0;
    synthMasterFaderPauseActiveFlags = 0;
    synthMasterFader[31].type = 1;

    for (i = 0; i < 8; ++i) {
        synthMasterFader[i + 23].type = 0;
    }

    synthMasterFader[21].volume = 1.f;
    synthMasterFader[22].volume = 1.f;
    inpInit(0);

    for (i = 0; i < 4; ++i) {
        synthAuxACallback[i] = NULL;
        synthAuxAMIDI[i] = 0xFF;
        synthAuxBCallback[i] = NULL;
        synthAuxBMIDI[i] = 0xFF;
        synthITDDefault[i].sfx = 0;
        synthITDDefault[i].music = 0;
    }

    macInit();
    vidInit();
    synthInitAllocationAids();

    for (i = 0; i < 16; ++i) {
        synthGlobalVariable[i] = 0;
    }

    voiceInitLastStarted();

    synthInitJobQueue();
    hwSetMesgCallback(synthHWMessageHandler);
}

void synthExit(void) {
    salFree(synthVoice);
}

#ifdef __cplusplus
}
#endif
