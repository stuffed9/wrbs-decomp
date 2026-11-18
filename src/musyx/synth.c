#include <musyx_internal.h>
#include <string.h>

// MusyX synthesizer core: starting sounds, the voice job queues and the voice handlers, master faders.
// Follows the AxioDL MusyX synth.c (via refs/pkmn-colosseum), but this version is older:
// no check_portamento (the portamento test is inline), no block handling in the voice starters, a different SynthHWMessageHandler.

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
u8 HwGetTimeOffset(void);
void HwKeyOff(u32 v);
void HwFrameDone(void);
void HwSetMesgCallback(void (*callback)(u32 mesg, u32 voiceID));
u32 MacStart(u16 macid, u8 priority, u8 maxVoices, u16 allocId, u8 key, u8 vol, u8 panning, u8 midi, u8 midiSet,
             u8 section, u16 step, u16 trackid, u8 new_vid, u8 vGroup, u8 studio, u32 itd);
void MacHandle(u32 deltaTime);
void MacInit(u8* auxBMIDI, u8* auxAMIDI, SYNTH_ITD* itd);
void MacSampleEndNotify(SYNTH_VOICE* sv);
void MacSetExternalKeyoff(SYNTH_VOICE* sv);
void MacSetPedalState(SYNTH_VOICE* svoice, u32 state);
u32 SndGetPitch(u8 key, u32 sInfo);
s32 SndPitchUpOne(u16 note);
s16 SndSin(u16 angle);
void SndConvertMs(u32* ms);
void* DataGetLayer(u16 cid, u16* n);
void* DataGetKeymap(u16 cid);
void SeqPause(u32 seqId);

static u32 SynthTicksPerSecond[9][16];
static SYNTH_JOBTAB SynthJobTable[32];
SYNTH_INFO SynthInfo;
SYNTHMasterFader SynthMasterFader[32];
u8 SynthTrackVolume[64];
void* SynthAuxAUser[4];
SND_AUX_CALLBACK SynthAuxACallback[4];
void* SynthAuxBUser[4];
SND_AUX_CALLBACK SynthAuxBCallback[4];
s32 SynthGlobalVariable[16];
CTRL_DEST InpAuxB[4][4];
CTRL_DEST InpAuxA[4][4];

u8 SndActive;
static u8 SynthJobTableIndex;
SYNTH_ITD SynthITDDefault[4];
u8 SynthAuxBMIDISet[4];
u8 SynthAuxBMIDI[4];
u8 SynthAuxAMIDISet[4];
u8 SynthAuxAMIDI[4];
u32 SynthMasterFaderPauseActiveFlags;
u32 SynthMasterFaderActiveFlags;
u8 SynthHasSurround;
u8 SynthIsMono;
SYNTH_VOICE* SynthVoice;
void (*SynthMessageCallback)(u32, u32);
u8 SynthIdleWaitActive;
u64 SynthRealTime;

static void SynthAddJob(SYNTH_VOICE* svoice, SYNTH_JOBTYPE jobType, u32 deltaTime);

void SynthSetBpm(u32 bpm, u8 set, u8 section) {
    if (set == 0xFF) {
        set = 8;
    }
    SynthTicksPerSecond[set][section] = ((bpm << 3) * 1536) / 240;
}

u32 SynthGetTicksPerSecond(SYNTH_VOICE* svoice) {
    return SynthTicksPerSecond[svoice->midiSet == 0xFF ? 8 : svoice->midiSet][svoice->section];
}

void SynthInitPortamento(SYNTH_VOICE* svoice) {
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
        InpSetMidiPortState(svoice->midi, svoice->midiSet, 1);
    }
}

u32 Do_voice_portamento(u8 key, u8 midi, u8 midiSet) {
    u32 i;
    u32 vid;
    u32 id;
    SYNTH_VOICE* sv;
    SYNTH_VOICE* last_sv;

    vid = SND_ID_ERROR;
    for (i = 0, sv = SynthVoice; i < SynthInfo.voiceNum; ++i, sv++) {
        if (sv->id != SND_ID_ERROR && sv->midi == midi && sv->midiSet == midiSet) {
            if ((sv->cFlags & 0x10) != 0 && (sv->cFlags & 0x10000000008) != 0x8 && HwIsActive(i)) {
                last_sv = sv;
                sv->portCurPitch = (sv->curNote << 16) + ((sv->curDetune << 16) / 100);
                sv->lastNote = sv->curNote;
                sv->curNote = key + ((sv->curNote & 0xFF) - sv->orgNote);
                sv->orgNote = key;
                sv->curDetune = 0;
                sv->portTime = 0;
                sv->cFlags |= 0x20000;
                VidRemoveVoiceReferences(&SynthVoice[i]);
                if (vid == SND_ID_ERROR) {
                    sv->child = SND_ID_ERROR;
                    sv->parent = SND_ID_ERROR;
                    vid = VidMakeNew(&SynthVoice[i], TRUE);
                    id = sv->id;
                } else {
                    SynthVoice[id & 0xFF].child = sv->id;
                    sv->parent = id;
                    id = sv->id;
                    VidMakeNew(&SynthVoice[i], FALSE);
                }
            }
        }
    }

    if (vid != SND_ID_ERROR) {
        VoiceSetLastStarted(last_sv);
        InpSetMidiLastNote(last_sv->midi, last_sv->midiSet, last_sv->curNote);
    }
    return vid;
}

static u32 CheckPortamento(u8 key, u8 midi, u8 midiSet) {
    u32 vid;

    if (InpGetMidiPortState(midi, midiSet) != 0) {
        vid = Do_voice_portamento(key & 0x7F, midi, midiSet);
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
    if ((l = DataGetLayer(layerID, &n)) == NULL) {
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
                id = MacStart(l->id, prio, maxVoices, allocId, k | (key & 0x80), v, p, midi, midiSet, section, step,
                              trackid, 0, vGroup, studio, itd);
                if (id != SND_ID_ERROR) {
                    vid = VidMakeRoot(&SynthVoice[id & 0xFF]);
                }
            } else {
                new_id = MacStart(l->id, prio, maxVoices, allocId, k | (key & 0x80), v, p, midi, midiSet, section,
                                  step, trackid, 0, vGroup, studio, itd);
                if (new_id != SND_ID_ERROR) {
                    SynthVoice[id & 0xFF].child = new_id;
                    SynthVoice[new_id & 0xFF].parent = id;
                    id = new_id;
                }
            }
            break;
        case 0x4000:
            if (vid == SND_ID_ERROR) {
                id = StartKeymap(l->id, prio, maxVoices, allocId, k | (key & 0x80), v, p, midi, midiSet, section,
                                 step, trackid, 0, vGroup, studio, itd);
                if (id != SND_ID_ERROR) {
                    vid = VidMakeRoot(&SynthVoice[id & 0xFF]);
                }
            } else {
                new_id = StartKeymap(l->id, prio, maxVoices, allocId, k | (key & 0x80), v, p, midi, midiSet,
                                     section, step, trackid, 0, vGroup, studio, itd);
                if (new_id != SND_ID_ERROR) {
                    SynthVoice[id & 0xFF].child = new_id;
                    SynthVoice[new_id & 0xFF].parent = id;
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

    if ((keymap = DataGetKeymap(keymapID)) != NULL) {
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
                return MacStart(keymap[o].id, prio, maxVoices, allocId, k | (key & 0x80), vol, panning, midi,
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

u32 SynthStartSound(u16 id, u8 prio, u8 max, u8 key, u8 vol, u8 panning, u8 midi, u8 midiSet, u8 section, u16 step,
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
        return MacStart(id, prio, max, id, key, vol, panning, midi, midiSet, section, step, trackid, 1, vGroup,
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

    cpitch = SndGetPitch(ccents / 65536, svoice->sInfo) * 65536;
    if ((curDetune = ccents & 0xFFFF) != 0) {
        cpitch += curDetune * ((SndPitchUpOne(cpitch / 65536) & 0xFFFF) - (cpitch / 65536));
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
    sv = &SynthVoice[i];
    if (!HwIsActive(i) && sv->addr == NULL) {
        goto end;
    }

    lowDeltaTime = SynthRealTime - sv->lastLowCallTime;
    sv->lastLowCallTime = SynthRealTime;
    for (j = 0; j < 2; ++j) {
        if (sv->lfo[j].period == 0) {
            continue;
        }
        sv->lfo[j].time += lowDeltaTime;
        sv->lfo[j].value = SndSin((sv->lfo[j].time % sv->lfo[j].period * 16) / (sv->lfo[j].period / 256));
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
        sv->vibCurOffset = SndSin((sv->vibCurTime % sv->vibPeriod * 16) / (sv->vibPeriod / 256));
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

    if ((sv->cFlags & 0x20000000000) != 0 && AdsrHandleLowPrecision(&sv->pitchADSR, &adsr_start, &adsr_delta)) {
        sv->cFlags &= ~0x20000000000;
    }

    ccents = sv->curNote * 65536 + (sv->curDetune * 65536) / 100;
    if ((sv->cFlags & 0x10010) != 0) {
        if (sv->midi != 0xFF) {
            pbend = InpGetPitchBend(sv);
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
        Modulation = InpGetModulation(sv);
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
        if (InpGetPortamento(sv) <= 0x1F80) {
            if ((sv->cFlags & 0x400) != 0) {
                sv->cFlags &= ~0x400;
                InpSetMidiPortState(sv->midi, sv->midiSet, 0);
            }
        } else {
            if ((sv->cFlags & 0x400) == 0) {
                SynthInitPortamento(sv);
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
    cpitch = ((cpitch >> 16) * InpGetDoppler(sv)) >> 13;
    sv->curPitch = cpitch;

    HwSetPitch(i, cpitch);
    SynthAddJob(sv, SYNTH_JOBTYPE_LOW, 0xF00);

end:
    if (sv->timeUsedByInput) {
        sv->timeUsedByInput = 0;
        sv->midiDirtyFlags = 0x1FFF;
    }
}

// TODO: the original computes voiceVol in both arms of the `track != 0xFF` test (the join is duplicated), so the volume int-to-float conversion happens inside the arm.
// Ours keeps one join; nothing else differs (89 lines, all from this shift and the stack slots).
static void ZeroOffsetHandler(u32 i) {
    SYNTH_VOICE* sv;
    u32 lowDeltaTime;
    u16 Modulation;
    f32 vol;
    f32 auxa;
    f32 auxb;
    f32 f;
    f32 voiceVol;
    u32 volUpdate;
    f32 lfo;
    f32 scale;
    f32 mscale;
    s32 pan;
    f32 postVol;

    sv = &SynthVoice[i];
    if (!HwIsActive(i) && sv->addr == NULL) {
        goto end;
    }

    lowDeltaTime = SynthRealTime - sv->lastZeroCallTime;
    sv->lastZeroCallTime = SynthRealTime;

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

    f = SynthMasterFader[sv->vGroup].pauseVol * SynthMasterFader[sv->vGroup].volume *
        SynthMasterFader[sv->fxFlag ? 22 : 21].volume;

    if (sv->track != 0xFF) {
        vol = f * ((1.f / 127.f) * (f32)SynthTrackVolume[sv->track]);
    } else {
        vol = f;
    }
    voiceVol = (f32)sv->volume * (1.f / (8192.f * 1016.f)) * vol;

    if (vol != sv->lastVolFaderScale) {
        sv->lastVolFaderScale = vol;
        volUpdate = TRUE;
    }

    if ((sv->treScale | sv->treModAddScale) != 0) {
        Modulation = InpGetModulation(sv);
        lfo = (f32)(8192 - ((8192 - ((s16)InpGetTremolo(sv) - 8192)) >> 1)) * (1.f / 8192.f);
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
        voiceVol *= 1.f - lfo * (1.f - sv->treCurScale);
        volUpdate = TRUE;
    }

    if (SynthIsMono == 0) {
        if ((sv->cFlags & 0x200000000000) != 0 || (sv->midiDirtyFlags & 0x6) != 0) {
            sv->cFlags &= ~0x200000000000;
            pan = sv->panning[0] + ((InpGetPanning(sv) - 8192) << 9);
            sv->lastPan = CLAMP_INV(pan, 0, 0x7F0000);

            if (SynthHasSurround != 0) {
                if ((sv->lastSPan = sv->panning[1] + (InpGetSurPanning(sv) << 9)) > 0x7F0000) {
                    sv->lastSPan = 0x7F0000;
                }
            } else {
                sv->lastSPan = 0;
            }

            volUpdate = TRUE;
        } else if (SynthHasSurround == 0) {
            sv->lastSPan = 0;
        }
    } else {
        sv->lastPan = 0x400000;
        sv->lastSPan = 0;
    }

    if (volUpdate || (sv->midiDirtyFlags & 0xF01) != 0) {
        postVol = voiceVol * (1.f / 16383.f * (f32)InpGetVolume(sv));
        auxa = (f32)sv->revVolOffset * (1.f / 127.f) +
               ((1.f / 16383.f) * (f32)InpGetPreAuxA(sv) +
                (f32)sv->revVolScale * ((1.f / 16383.f) * (postVol * (f32)InpGetReverb(sv))) * (1.f / 127.f));
        auxb = (1.f / 16383.f) * (f32)InpGetPreAuxB(sv) + (1.f / 16383.f) * (postVol * (f32)InpGetPostAuxB(sv));
        sv->curOutputVolume = (u16)(postVol * 32767.f);
        HwSetVolume(i, sv->volTable, postVol, sv->lastPan, sv->lastSPan, auxa, auxb);
    }
    if (sv->age != 0) {
        if ((s32)(sv->age -= sv->ageSpeed * lowDeltaTime) < 0) {
            sv->age = 0;
        }
        HwSetPriority(i, sv->prio << 24 | sv->age >> 15);
    }

    SynthAddJob(sv, SYNTH_JOBTYPE_ZERO, (5 - HwGetTimeOffset()) * 256);

end:
    if (sv->timeUsedByInput) {
        sv->timeUsedByInput = 0;
        sv->midiDirtyFlags = 0x1FFF;
    }
}

static void EventHandler(u32 i) {
    SYNTH_VOICE* sv;

    sv = &SynthVoice[i];
    if (!HwIsActive(i) && sv->addr == NULL) {
        goto end;
    }

    MacSetPedalState(sv, InpGetPedal(sv) > 0x1F80);

    if ((sv->cFlags & 0x20) != 0) {
        sv->cFlags &= ~0x20;
        sv->cFlags |= 0x10;
        HwStart(i, sv->studio);
    }

    if ((sv->cFlags & 0x10000000090) == 0x90) {
        sv->cFlags &= ~0x90;
        HwKeyOff(i);
        if ((sv->cFlags & 0x20000000000) != 0 && AdsrRelease(&sv->pitchADSR)) {
            sv->cFlags &= ~0x20000000000;
        }
    }

end:
    if (sv->timeUsedByInput) {
        sv->timeUsedByInput = 0;
        sv->midiDirtyFlags = 0x1FFF;
    }
}

static void SynthAddJob(SYNTH_VOICE* svoice, SYNTH_JOBTYPE jobType, u32 deltaTime) {
    SYNTH_QUEUE* newJq;
    SYNTH_QUEUE** root;
    u8 jobTabIndex;
    SYNTH_JOBTAB* jobTab;

    jobTabIndex = ((deltaTime / 256) + SynthJobTableIndex) & 0x1F;
    jobTab = &SynthJobTable[jobTabIndex];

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
                SynthJobTable[newJq->jobTabIndex].lowPrecision = newJq->next;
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
                SynthJobTable[newJq->jobTabIndex].zeroOffset = newJq->next;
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

void SynthStartSynthJobHandling(SYNTH_VOICE* svoice) {
    svoice->lastLowCallTime = SynthRealTime;
    svoice->lastZeroCallTime = SynthRealTime;
    SynthAddJob(svoice, SYNTH_JOBTYPE_LOW, 0);
    SynthAddJob(svoice, SYNTH_JOBTYPE_ZERO, 0);
}

void SynthForceLowPrecisionUpdate(SYNTH_VOICE* svoice) {
    SynthAddJob(svoice, SYNTH_JOBTYPE_LOW, 0);
    SynthAddJob(svoice, SYNTH_JOBTYPE_ZERO, 0);
}

void SynthKeyStateUpdate(SYNTH_VOICE* svoice) {
    SynthAddJob(svoice, SYNTH_JOBTYPE_EVENT, 0);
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
        SeqStop(smf->seqId);
        break;
    case 2:
        SeqPause(smf->seqId);
        break;
    case 3:
        SeqMute(smf->seqId, 0, 0);
        break;
    }
}

static void HandleVoices(void) {
    SYNTH_JOBTAB* jTab = &SynthJobTable[SynthJobTableIndex];

    HandleJobQueue(&jTab->lowPrecision, LowPrecisionHandler);
    HandleJobQueue(&jTab->event, EventHandler);
    HandleJobQueue(&jTab->zeroOffset, ZeroOffsetHandler);
    SynthJobTableIndex = (SynthJobTableIndex + 1) & 0x1F;
}

void SynthHandle(u32 deltaTime) {
    u32 i;
    u32 s;
    SYNTHMasterFader* smf;
    u32 testFlag;

    if (SynthInfo.numSamples == 0) {
        return;
    }

    MacHandle(deltaTime);
    HandleVoices();

    if (HwGetTimeOffset() == 0) {
        if ((SynthMasterFaderActiveFlags | SynthMasterFaderPauseActiveFlags) != 0) {
            for (i = 0, smf = SynthMasterFader, testFlag = 1; i < 32; testFlag <<= 1, ++i, ++smf) {
                if ((SynthMasterFaderActiveFlags & testFlag) != 0) {
                    smf->volume = smf->target - smf->time * (smf->target - smf->start);
                    if ((smf->time -= smf->deltaTime) <= 0.f) {
                        smf->volume = smf->target;
                        HandleFaderTermination(smf);
                        if ((SynthMasterFaderActiveFlags &= ~testFlag) == 0 && SynthMasterFaderPauseActiveFlags == 0) {
                            break;
                        }
                    }
                }

                if ((SynthMasterFaderPauseActiveFlags & testFlag) != 0) {
                    // The original writes volume here, not pauseVol (see docs/maybe bugs.md).
                    smf->volume = smf->pauseTarget - smf->pauseTime * (smf->pauseTarget - smf->pauseStart);
                    if ((smf->pauseTime -= smf->pauseDeltaTime) <= 0.f) {
                        smf->pauseVol = smf->pauseTarget;
                        if ((SynthMasterFaderPauseActiveFlags &= ~testFlag) == 0 && SynthMasterFaderActiveFlags == 0) {
                            break;
                        }
                    }
                }
            }
        }

        for (s = 0; s < 4; ++s) {
            if (SynthAuxAMIDI[s] != 0xFF) {
                SND_AUX_INFO info;
                for (i = 0; i < 4; ++i) {
                    info.data.parameterUpdate.para[i] = InpGetAuxA(s, i, SynthAuxAMIDI[s], SynthAuxAMIDISet[s]);
                }
                SynthAuxACallback[s](1, &info, SynthAuxAUser[s]);
            }

            if (SynthAuxBMIDI[s] != 0xFF) {
                SND_AUX_INFO info;
                for (i = 0; i < 4; ++i) {
                    info.data.parameterUpdate.para[i] = InpGetAuxB(s, i, SynthAuxBMIDI[s], SynthAuxBMIDISet[s]);
                }
                SynthAuxBCallback[s](1, &info, SynthAuxBUser[s]);
            }
        }
    }

    HwFrameDone();
    SynthRealTime += deltaTime;
}

SND_VOICEID SynthFXStart(u16 fid, u8 vol, u8 pan, u8 studio, u32 itd) {
    FX_TAB* fx;
    u32 v;

    v = SND_ID_ERROR;
    if ((fx = DataGetFX(fid)) != NULL) {
        if (vol == 0xFF) {
            vol = fx->volume;
        }

        if (pan == 0xFF) {
            pan = fx->panning;
        }

        v = SynthStartSound(fx->macro, fx->priority, fx->maxVoices, fx->key | 0x80, vol, pan, 0xFF, 0xFF, 0, 0, 0xFF,
                            fx->vGroup, 0, studio, itd);
    }

    return v;
}

u32 SynthFXSetCtrl(SND_VOICEID vid, u8 ctrl, u8 value) {
    u32 i;
    u32 ret;

    ret = FALSE;
    vid = VidGetInternalId(vid);

    while (vid != SND_ID_ERROR) {
        i = vid & 0xFF;
        if (vid == SynthVoice[i].id) {
            if ((SynthVoice[i].cFlags & 0x2) != 0) {
                InpSetMidiCtrl(ctrl, i, SynthVoice[i].setup_midiSet, value);
            } else {
                InpSetMidiCtrl(ctrl, i, SynthVoice[i].midiSet, value);
            }

            vid = SynthVoice[i].child;
            ret = TRUE;
        } else {
            return ret;
        }
    }

    return ret;
}

u32 SynthFXSetCtrl14(SND_VOICEID vid, u8 ctrl, u16 value) {
    u32 i;
    u32 ret;

    ret = FALSE;
    vid = VidGetInternalId(vid);

    while (vid != SND_ID_ERROR) {
        i = vid & 0xFF;
        if (vid == SynthVoice[i].id) {
            if ((SynthVoice[i].cFlags & 0x2) != 0) {
                InpSetMidiCtrl14(ctrl, i, SynthVoice[i].setup_midiSet, value);
            } else {
                InpSetMidiCtrl14(ctrl, i, SynthVoice[i].midiSet, value);
            }

            vid = SynthVoice[i].child;
            ret = TRUE;
        } else {
            return ret;
        }
    }

    return ret;
}

void SynthFXCloneMidiSetup(SYNTH_VOICE* dest, SYNTH_VOICE* src) {
    InpFXCopyCtrl(SND_MIDICTRL_VOLUME, dest, src);
    InpFXCopyCtrl(SND_MIDICTRL_PANNING, dest, src);
    InpFXCopyCtrl(SND_MIDICTRL_REVERB, dest, src);
    InpFXCopyCtrl(SND_MIDICTRL_PITCHBEND, dest, src);
    InpFXCopyCtrl(SND_MIDICTRL_DOPPLER, dest, src);
}

u32 SynthSendKeyOff(SND_VOICEID voiceid) {
    u32 i;
    u32 ret;

    ret = FALSE;

    if (SndActive != 0) {
        voiceid = VidGetInternalId(voiceid);

        while (voiceid != SND_ID_ERROR) {
            i = voiceid & 0xFF;

            if (voiceid == SynthVoice[i].id) {
                MacSetExternalKeyoff(&SynthVoice[i]);
                ret = TRUE;
            }

            voiceid = SynthVoice[i].child;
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

void SynthVolume(u8 volume, u16 time, u8 vGroup, u8 seqMode, u32 seqId) {
    u32 ltime;
    u32 i;
    u8 type;
    SYNTHMasterFader* smf;

    if ((ltime = time) != 0) {
        SndConvertMs(&ltime);
    }

    switch (vGroup) {
    case SND_ALL_VOLGROUPS:
        for (smf = SynthMasterFader, i = 0; i < 32; ++i, ++smf) {
            if (smf->type == 0 || smf->type == 1) {
                SetupFader(smf, volume, ltime, seqMode, SND_ID_ERROR);
                SynthMasterFaderActiveFlags |= 1 << i;
            }
        }
        return;

    case SND_USERALL_VOLGROUPS:
        for (smf = SynthMasterFader, i = 0; i < 32; ++i, ++smf) {
            if (smf->type == 2 || smf->type == 3) {
                SetupFader(smf, volume, ltime, seqMode, SND_ID_ERROR);
                SynthMasterFaderActiveFlags |= 1 << i;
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
        for (smf = SynthMasterFader, i = 0; i < 32; ++i, ++smf) {
            if (smf->type == type) {
                SetupFader(smf, volume, ltime, seqMode, SND_ID_ERROR);
                SynthMasterFaderActiveFlags |= 1 << i;
            }
        }
        return;

    default:
        SetupFader(&SynthMasterFader[vGroup], volume, ltime, seqMode, seqId);
        SynthMasterFaderActiveFlags |= 1 << vGroup;
        return;
    }
}

u8 SynthIsFadeOutActive(u8 vGroup) {
    if (SynthMasterFader[vGroup].type != 4 && (SynthMasterFaderActiveFlags & (1 << vGroup)) != 0 &&
        SynthMasterFader[vGroup].start > SynthMasterFader[vGroup].target) {
        return TRUE;
    }
    return FALSE;
}

void SynthSetMusicVolumeType(u8 vGroup, u8 type) {
    if (SndActive) {
        SynthMasterFader[vGroup].type = type;
    }
}

static void SynthHWMessageHandler(u32 mesg, u32 voiceID) {
    switch (mesg) {
    case 0:
        if (voiceID == SynthVoice[voiceID & 0xFF].id) {
            MacSampleEndNotify(&SynthVoice[voiceID & 0xFF]);
        }
        break;

    case 1:
        VoiceKill(voiceID & 0xFF);
        break;
    }
}

static void SynthInitJobQueue(void) {
    u8 i;

    for (i = 0; i < 32; ++i) {
        SynthJobTable[i].lowPrecision = NULL;
        SynthJobTable[i].event = NULL;
        SynthJobTable[i].zeroOffset = NULL;
    }

    SynthJobTableIndex = 0;
}

void SynthInit(u32 mixFrq, u32 numVoices) {
    u32 i;

    SynthRealTime = 0;
    SynthInfo.mixFrq = mixFrq;
    SynthSetBpm(120, 255, 0);
    SynthIsMono = 0;
    SynthHasSurround = 0;
    SynthMessageCallback = NULL;

    SynthVoice = salMalloc(numVoices * sizeof(SYNTH_VOICE));
    memset(SynthVoice, 0, numVoices * sizeof(SYNTH_VOICE));

    for (i = 0; i < numVoices; ++i) {
        SynthVoice[i].id = 0xFFFFFFFF;
        SynthVoice[i].cFlags = 0;
        SynthVoice[i].age = 0;
        SynthVoice[i].prio = 0;
        SynthVoice[i].midi = 0xFF;
        SynthVoice[i].volume = 0;
        SynthVoice[i].volTable = 0;
        SynthVoice[i].revVolScale = 128;
        SynthVoice[i].revVolOffset = 0;
        SynthVoice[i].panning[0] = SynthVoice[i].panTarget[0] = 0x400000;
        SynthVoice[i].panning[1] = SynthVoice[i].panTarget[1] = 0;
        SynthVoice[i].sweepOff[0] = 0;
        SynthVoice[i].sweepOff[1] = 0;
        SynthVoice[i].sweepNum[0] = 0;
        SynthVoice[i].sweepNum[1] = 0;
        SynthVoice[i].block = 0;
        SynthVoice[i].vGroup = 23;
        SynthVoice[i].keyGroup = 0;
        SynthVoice[i].itdMode = 1;
        SynthVoice[i].lfo[0].period = 0;
        SynthVoice[i].lfo[0].value = 0;
        SynthVoice[i].lfo[0].lastValue = 0x7FFF;
        SynthVoice[i].lfo[1].period = 0;
        SynthVoice[i].lfo[1].value = 0;
        SynthVoice[i].lfo[1].lastValue = 0x7FFF;
        SynthVoice[i].portTime = 100;
        SynthVoice[i].portType = 0;
        SynthVoice[i].studio = 0;
        SynthVoice[i].lowPrecisionJob.voice = i;
        SynthVoice[i].lowPrecisionJob.jobTabIndex = 0xFF;
        SynthVoice[i].zeroOffsetJob.voice = i;
        SynthVoice[i].zeroOffsetJob.jobTabIndex = 0xFF;
        SynthVoice[i].eventJob.voice = i;
        SynthVoice[i].eventJob.jobTabIndex = 0xFF;
    }

    for (i = 0; i < 32; ++i) {
        SynthMasterFader[i].volume = 0.f;
        SynthMasterFader[i].pauseVol = 1.f;
        SynthMasterFader[i].type = 4;
    }

    SynthMasterFaderActiveFlags = 0;
    SynthMasterFaderPauseActiveFlags = 0;
    SynthMasterFader[31].type = 1;

    for (i = 0; i < 8; ++i) {
        SynthMasterFader[i + 23].type = 0;
    }

    SynthMasterFader[21].volume = 1.f;
    SynthMasterFader[22].volume = 1.f;
    InpInit(0);

    for (i = 0; i < 4; ++i) {
        SynthAuxACallback[i] = NULL;
        SynthAuxAMIDI[i] = 0xFF;
        SynthAuxBCallback[i] = NULL;
        SynthAuxBMIDI[i] = 0xFF;
        SynthITDDefault[i].sfx = 0;
        SynthITDDefault[i].music = 0;
    }

    // TODO: the original keeps the three arrays' addresses in r3-r5 through the loop above and passes them to MacInit; only registers differ.
    MacInit(SynthAuxBMIDI, SynthAuxAMIDI, SynthITDDefault);
    VidInit();
    SynthInitAllocationAids();

    for (i = 0; i < 16; ++i) {
        SynthGlobalVariable[i] = 0;
    }

    VoiceInitLastStarted();

    SynthInitJobQueue();
    HwSetMesgCallback(SynthHWMessageHandler);
}

void SynthExit(void) {
    salFree(SynthVoice);
}
