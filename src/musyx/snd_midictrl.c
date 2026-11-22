#include <musyx_internal.h>
#include <string.h>

#ifdef __cplusplus
extern "C" {
#endif

// Follows the MusyX snd_midictrl.c in refs/pkmn-colosseum (2.0 layout), with the older struct sizes of this version.

#define MIN(a, b) ((a) > (b) ? (b) : (a))
#define CLAMP(value, min, max) ((value) > (max) ? (max) : (value) < (min) ? (min) : (value))
#define CLAMP_INV(value, min, max) ((value) < (min) ? (min) : (value) > (max) ? (max) : (value))

static u8 midi_lastNote[8][16];

static u8 fx_lastNote[64];

static u8 midi_ctrl[8][16][134];

static u8 fx_ctrl[64][134];

static u8 midi_portstate[8][16];

static u8 fx_portstate[64];

static u32 inpGlobalMIDIDirtyFlags[8][16];

static CHANNEL_DEFAULTS inpChannelDefaults[8][16];

static CHANNEL_DEFAULTS inpFXChannelDefaults[64];

static void inpResetGlobalMIDIDirtyFlags() {
    u32 i, j;
    for (i = 0; i < 8; ++i) {
        for (j = 0; j < 16; ++j) {
            inpGlobalMIDIDirtyFlags[i][j] = 0xFF;
        }
    }
}

static u32 inpResetGlobalMIDIDirtyFlag(u8 chan, u8 midiSet, u32 flag) {
    u32 ret;
    MUSY_ASSERT(midiSet != SYNTH_FX_MIDISET);
    if ((ret = (flag & inpGlobalMIDIDirtyFlags[midiSet][chan]) != 0) != 0) {
        inpGlobalMIDIDirtyFlags[midiSet][chan] &= ~flag;
    }
    return ret;
}

void InpSetGlobalMIDIDirtyFlag(u8 chan, u8 midiSet, s32 flag) {
    MUSY_ASSERT(midiSet != SYNTH_FX_MIDISET);
    inpGlobalMIDIDirtyFlags[midiSet][chan] |= flag;
}

static inline void inpSetRPNHi(u8 set, u8 channel, u8 value) {
    u16 rpn;
    u32 i;
    u8 range;

    rpn = (midi_ctrl[set][channel][100]) | (midi_ctrl[set][channel][101] << 8);
    switch (rpn) {
    case 0:
        range = value > 24 ? 24 : value;
        inpChannelDefaults[set][channel].pbRange = range;

        for (i = 0; i < SynthInfo.voiceNum; ++i) {
            if (set == SynthVoice[i].midiSet && channel == SynthVoice[i].midi) {
                SynthVoice[i].pbUpperKeyRange = range;
                SynthVoice[i].pbLowerKeyRange = range;
            }
        }
        break;
    default:
        break;
    }
}

static inline void inpSetRPNLo(u8 set, u8 channel, u8 value) {
}

static inline void inpSetRPNDec(u8 set, u8 channel) {
    u16 rpn;
    u32 i;
    u8 range;

    rpn = (midi_ctrl[set][channel][100]) | (midi_ctrl[set][channel][101] << 8);
    switch (rpn) {
    case 0:
        range = inpChannelDefaults[set][channel].pbRange;
        if (range != 0) {
            --range;
        }
        inpChannelDefaults[set][channel].pbRange = range;
        for (i = 0; i < SynthInfo.voiceNum; ++i) {
            if (set == SynthVoice[i].midiSet && channel == SynthVoice[i].midi) {
                SynthVoice[i].pbUpperKeyRange = range;
                SynthVoice[i].pbLowerKeyRange = range;
            }
        }
        break;
    default:
        break;
    }
}

static inline void inpSetRPNInc(u8 set, u8 channel) {
    u16 rpn;
    u32 i;
    u8 range;

    rpn = (midi_ctrl[set][channel][100]) | (midi_ctrl[set][channel][101] << 8);
    switch (rpn) {
    case 0:
        range = inpChannelDefaults[set][channel].pbRange;
        if (range < 24) {
            ++range;
        }

        inpChannelDefaults[set][channel].pbRange = range;
        for (i = 0; i < SynthInfo.voiceNum; ++i) {
            if (set == SynthVoice[i].midiSet && channel == SynthVoice[i].midi) {
                SynthVoice[i].pbUpperKeyRange = range;
                SynthVoice[i].pbLowerKeyRange = range;
            }
        }
        break;
    default:
        break;
    }
}

void InpSetMidiCtrl(u8 ctrl, u8 channel, u8 set, u8 value) {
    u32 i;
    if (channel == 0xFF) {
        return;
    }

    if (set != 0xFF) {
        switch (ctrl) {
        case 6:
            inpSetRPNHi(set, channel, value);
            break;
        case 38:
            inpSetRPNLo(set, channel, value);
            break;
        case 96:
            inpSetRPNDec(set, channel);
            break;
        case 97:
            inpSetRPNInc(set, channel);
            break;
        }

        midi_ctrl[set][channel][ctrl] = (value & 0x7f);
        for (i = 0; i < SynthInfo.voiceNum; ++i) {
            if (set == SynthVoice[i].midiSet && channel == SynthVoice[i].midi) {
                SynthVoice[i].midiDirtyFlags = 0x1fff;
                SynthKeyStateUpdate(&SynthVoice[i]);
            }
        }
        inpGlobalMIDIDirtyFlags[set][channel] = 0xff;
    } else {
        switch (ctrl) {
        case 6:
            inpSetRPNHi(set, channel, value);
            break;
        case 38:
            inpSetRPNLo(set, channel, value);
            break;
        case 96:
            inpSetRPNDec(set, channel);
            break;
        case 97:
            inpSetRPNInc(set, channel);
            break;
        }

        fx_ctrl[channel][ctrl] = value & 0x7f;
        for (i = 0; i < SynthInfo.voiceNum; ++i) {
            if (set == SynthVoice[i].midiSet && channel == SynthVoice[i].midi) {
                SynthVoice[i].midiDirtyFlags = 0x1fff;
                SynthKeyStateUpdate(&SynthVoice[i]);
            }
        }
    }
}

void InpSetMidiCtrl14(u8 ctrl, u8 channel, u8 set, u16 value) {
    if (channel == 0xFF) {
        return;
    }

    if (ctrl < 64) {
        InpSetMidiCtrl(ctrl & 31, channel, set, value >> 7);
        InpSetMidiCtrl((ctrl & 31) + 32, channel, set, value & 0x7f);
    } else if (ctrl == 128 || ctrl == 129) {
        InpSetMidiCtrl(ctrl & 254, channel, set, value >> 7);
        InpSetMidiCtrl((ctrl & 254) + 1, channel, set, value & 0x7f);
    } else if (ctrl == 132 || ctrl == 133) {
        InpSetMidiCtrl(ctrl & 254, channel, set, value >> 7);
        InpSetMidiCtrl((ctrl & 254) + 1, channel, set, value & 0x7f);
    } else {
        InpSetMidiCtrl(ctrl, channel, set, value >> 7);
    }
}

static const u8 InpColdMIDIDefaults[134] = {
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x7F, 0x00, 0x00, 0x40, 0x7F, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x7F, 0x7F, 0x7F, 0x7F, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x40, 0x00, 0x00, 0x00, 0x40, 0x00,
};
static const u8 InpWarmMIDIDefaults[134] = {
    0xFF, 0x00, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0x7F, 0xFF, 0xFF, 0xFF,
    0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF,
    0xFF, 0xFF, 0xFF, 0x00, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0x7F, 0xFF,
    0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF,
    0xFF, 0xFF, 0xFF, 0xFF, 0x00, 0x00, 0x00, 0x00, 0xFF, 0x00, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF,
    0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF,
    0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF,
    0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF,
    0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0x40, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF,
};

void InpResetMidiCtrl(u8 ch, u8 set, u32 coldReset) {
    const u8* values;
    u8* dest;
    u32 i;

    values = (coldReset ? InpColdMIDIDefaults : InpWarmMIDIDefaults);
    dest = set != 0xFF ? midi_ctrl[set][ch] : fx_ctrl[ch];

    if (coldReset) {
        memcpy(dest, values, 134);
    } else {
        for (i = 0; i < 134; ++i) {
            if (values[i] != 0xFF) {
                dest[i] = values[i];
            }
        }
    }

    InpSetMidiLastNote(ch, set, 0xFF);
    InpSetMidiPortState(ch, set, 0);
}

u16 InpGetMidiCtrl(u8 ctrl, u8 channel, u8 set) {
    if (channel != 0xff) {
        if (set != 0xff) {
            if (ctrl < 0x40) {
                return midi_ctrl[set][channel][ctrl & 0x1f] << 7 | midi_ctrl[set][channel][(ctrl & 0x1f) + 0x20];
            }
            if (ctrl < 0x46) {
                return midi_ctrl[set][channel][ctrl] < 0x40 ? 0 : 0x3fff;
            }
            if (ctrl >= 0x60 && ctrl < 0x66) {
                return 0;
            }
            if ((ctrl == 0x80) || (ctrl == 0x81)) {
                return midi_ctrl[set][channel][ctrl & 0xfe] << 7 | midi_ctrl[set][channel][(ctrl & 0xfe) + 1];
            }
            if ((ctrl == 0x84) || (ctrl == 0x85)) {
                return midi_ctrl[set][channel][ctrl & 0xfe] << 7 | midi_ctrl[set][channel][(ctrl & 0xfe) + 1];
            }

            return midi_ctrl[set][channel][ctrl] << 7;
        }
        if (ctrl < 0x40) {
            return fx_ctrl[channel][ctrl & 0x1f] << 7 | fx_ctrl[channel][(ctrl & 0x1f) + 0x20];
        }
        if (ctrl < 0x46) {
            return fx_ctrl[channel][ctrl] < 0x40 ? 0 : 0x3fff;
        }
        if (ctrl >= 0x60 && ctrl < 0x66) {
            return 0;
        }
        if ((ctrl == 0x80) || (ctrl == 0x81)) {
            return fx_ctrl[channel][ctrl & 0xfe] << 7 | fx_ctrl[channel][(ctrl & 0xfe) + 1];
        }
        if ((ctrl == 0x84) || (ctrl == 0x85)) {
            return fx_ctrl[channel][ctrl & 0xfe] << 7 | fx_ctrl[channel][(ctrl & 0xfe) + 1];
        }
        return fx_ctrl[channel][ctrl] << 7;
    }
    return 0;
}

CHANNEL_DEFAULTS* InpGetChannelDefaults(u8 midi, u8 midiSet) {
    if (midiSet == 0xFF) {
        return &inpFXChannelDefaults[midi];
    }

    return &inpChannelDefaults[midiSet][midi];
}

void InpResetChannelDefaults(u8 midi, u8 midiSet) {
    CHANNEL_DEFAULTS* channelDefaults;
    channelDefaults = midiSet != 0xFF ? &inpChannelDefaults[midiSet][midi] : &inpFXChannelDefaults[midi];
    channelDefaults->pbRange = 2;
}

void InpAddCtrl(CTRL_DEST* dest, u8 ctrl, s32 scale, u8 comb, u32 isVar) {
    u8 n;
    if (comb == 0) {
        dest->numSource = 0;
    }

    if (dest->numSource < 4) {
        n = dest->numSource++;
        if (isVar == 0) {
            ctrl = InpTranslateExCtrl(ctrl);
        } else {
            comb |= 0x10;
        }

        dest->source[n].midiCtrl = ctrl;
        dest->source[n].combine = comb;
        dest->source[n].scale = scale;
    }
}

void InpFXCopyCtrl(u8 ctrl, SYNTH_VOICE* dvoice, SYNTH_VOICE* svoice) {
    u8 di;
    u8 si;
    di = dvoice->id;
    si = svoice->id;

    if (ctrl < 64) {
        fx_ctrl[di][ctrl & 31] = fx_ctrl[si][ctrl & 31];
        fx_ctrl[di][(ctrl & 31) + 32] = fx_ctrl[si][(ctrl & 31) + 32];
    } else if (ctrl == 128 || ctrl == 129) {
        fx_ctrl[di][ctrl & 254] = fx_ctrl[si][ctrl & 254];
        fx_ctrl[di][(ctrl & 254) + 1] = fx_ctrl[si][(ctrl & 254) + 1];
    } else if (ctrl == 132 || ctrl == 133) {
        fx_ctrl[di][ctrl & 254] = fx_ctrl[si][ctrl & 254];
        fx_ctrl[di][(ctrl & 254) + 1] = fx_ctrl[si][(ctrl & 254) + 1];
    } else {
        fx_ctrl[di][ctrl] = fx_ctrl[si][ctrl];
    }
}

void InpSetMidiLastNote(u8 midi, u8 midiSet, u8 key) {
    if (midiSet != 0xFF) {
        midi_lastNote[midiSet][midi] = key;
    } else {
        fx_lastNote[midi] = key;
    }
}

u8 InpGetMidiLastNote(u8 midi, u8 midiSet) {
    if (midiSet != 0xFF) {
        return midi_lastNote[midiSet][midi];
    }
    return fx_lastNote[midi];
}

void InpSetMidiPortState(u8 midi, u8 midiSet, u8 state) {
    if (midiSet != 0xFF) {
        midi_portstate[midiSet][midi] = state;
    } else {
        fx_portstate[midi] = state;
    }
}

u8 InpGetMidiPortState(u8 midi, u8 midiSet) {
    if (midiSet != 0xFF) {
        return midi_portstate[midiSet][midi];
    }
    return fx_portstate[midi];
}

static u16 _GetInputValue(SYNTH_VOICE* svoice, CTRL_DEST* inp, u8 midi, u8 midiSet) {
    u32 i;
    u32 value;
    u8 ctrl;
    s32 tmp;
    s32 vtmp;
    u32 sign;

    for (value = 0, i = 0; i < inp->numSource; ++i) {
        if (inp->source[i].combine & 0x10) {
            tmp = (svoice != NULL ? VarGet(svoice, 0, inp->source[i].midiCtrl) : 0);
            goto block_18;
        }
        ctrl = inp->source[i].midiCtrl;
        if (ctrl == 128 || ctrl == 1 || ctrl == 10 || ctrl == 160 || ctrl == 161 || ctrl == 131) {
            switch (ctrl) {
            case 160:
            case 161:
                if (svoice != NULL) {
                    tmp = svoice->lfo[ctrl - 160].value << 1;
                    svoice->lfoUsedByInput[ctrl - 160] = 1;
                } else {
                    tmp = 0;
                }
                break;
            default:
                tmp = InpGetMidiCtrl(ctrl, midi, midiSet) - 0x2000;
                break;
            }
        block_18:
            tmp = (tmp * (inp->source[i].scale >> 1)) >> 15;
            tmp = CLAMP_INV(tmp, -0x2000, 0x1FFF);
            switch (inp->source[i].combine & 15) {
            case 0:
                value = tmp + 0x2000;
                sign = TRUE;
                break;
            case 1:
                if (sign != FALSE) {
                    vtmp = (value + tmp);
                    vtmp -= 0x2000;
                    value = CLAMP_INV(vtmp, -0x2000, 0x1FFF) + 0x2000;
                } else {
                    vtmp = value + tmp;
                    value = CLAMP(vtmp, 0, 0x3FFF);
                }
                break;
            case 2:
                if (sign != FALSE) {
                    vtmp = (s32)((value - 0x2000) * tmp) >> 13;
                } else {
                    vtmp = (tmp * value) >> 13;
                    sign = TRUE;
                }
                value = CLAMP_INV(vtmp, -0x2000, 0x1FFF) + 0x2000;
                break;
            case 3:
                if (sign != FALSE) {
                    vtmp = (value - 0x2000) - tmp;
                    value = CLAMP_INV(vtmp, -0x2000, 0x1FFF) + 0x2000;
                } else {
                    vtmp = value - tmp;
                    value = CLAMP(vtmp, 0, 0x3FFF);
                }
                break;
            }
        } else {
            switch (ctrl) {
            case 162:
                if (svoice != NULL) {
                    tmp = svoice->orgNote << 7;
                } else {
                    tmp = 0;
                }
                break;
            case 163:
                tmp = svoice != NULL ? svoice->orgVolume >> 9 : 0;
                break;
            case 164:
                if (svoice != NULL) {
                    tmp = (SynthRealTime - svoice->macStartTime) >> 8;
                    if (tmp > 0x3fff) {
                        tmp = 0x3fff;
                    }
                    svoice->timeUsedByInput = 1;
                } else {
                    tmp = 0;
                }
                break;
            default:
                tmp = InpGetMidiCtrl(ctrl, midi, midiSet);
                break;
            }
            tmp = (tmp * (inp->source[i].scale >> 1)) >> 15;
            if (tmp > 0x3FFF) {
                tmp = 0x3FFF;
            }
            switch (inp->source[i].combine & 0xF) {
            case 0:
                value = tmp;
                sign = FALSE;
                break;
            case 1:
                if (sign != FALSE) {
                    vtmp = (value + tmp);
                    vtmp -= 0x2000;
                    value = CLAMP_INV(vtmp, -0x2000, 0x1FFF) + 0x2000;
                } else {
                    value += tmp;
                    value = MIN(value, 0x3FFF);
                }
                break;
            case 2:
                if (sign != FALSE) {
                    vtmp = (s32)(tmp * (value - 0x2000)) >> 14;
                    value = CLAMP_INV(vtmp, -0x2000, 0x1FFF) + 0x2000;
                } else {
                    value = ((value * tmp) >> 0xE);
                    value = MIN(value, 0x3FFF);
                }
                break;
            case 3:
                if (sign != FALSE) {
                    vtmp = (value - 0x2000) - tmp;
                    value = CLAMP_INV(vtmp, -0x2000, 0x1FFF) + 0x2000;
                } else {
                    vtmp = value - tmp;
                    value = CLAMP(vtmp, 0, 0x3FFF);
                }
                break;
            }
        }
    }
    inp->oldValue = value;
    return value;
}

static u16 GetInputValue(SYNTH_VOICE* svoice, CTRL_DEST* inp, u32 dirtyMask) {
    if (!(svoice->midiDirtyFlags & dirtyMask)) {
        return inp->oldValue;
    }

    svoice->midiDirtyFlags &= ~dirtyMask;

    return _GetInputValue(svoice, inp, svoice->midi, svoice->midiSet);
}

static u16 GetGlobalInputValue(CTRL_DEST* inp, u32 dirtyMask, u8 midi, u8 midiSet) {
    if (!inpResetGlobalMIDIDirtyFlag(midi, midiSet, dirtyMask)) {
        return inp->oldValue;
    }
    return _GetInputValue(NULL, inp, midi, midiSet);
}

u16 InpGetVolume(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpVolume, 0x1);
}

u16 InpGetPanning(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpPanning, 0x2);
}

u16 InpGetSurPanning(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpSurroundPanning, 0x4);
}

u16 InpGetPitchBend(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpPitchBend, 0x8);
}

u16 InpGetDoppler(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpDoppler, 0x10);
}

u16 InpGetModulation(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpModulation, 0x20);
}

u16 InpGetPedal(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpPedal, 0x40);
}

u16 InpGetPortamento(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpPortamento, 0x80);
}

u16 InpGetPreAuxA(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpPreAuxA, 0x100);
}

u16 InpGetReverb(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpReverb, 0x200);
}

u16 InpGetPreAuxB(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpPreAuxB, 0x400);
}

u16 InpGetPostAuxB(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpPostAuxB, 0x800);
}

u16 InpGetTremolo(SYNTH_VOICE* svoice) {
    return GetInputValue(svoice, &svoice->inpTremolo, 0x1000);
}

u16 InpGetAuxA(u8 studio, u8 index, u8 midi, u8 midiSet) {
    static u32 dirtyMask[4] = {0x80000001, 0x80000002, 0x80000004, 0x80000008};
    return GetGlobalInputValue(&InpAuxA[studio][index], dirtyMask[index], midi, midiSet);
}

u16 InpGetAuxB(u8 studio, u8 index, u8 midi, u8 midiSet) {
    static u32 dirtyMask[4] = {0x80000010, 0x80000020, 0x80000040, 0x80000080};
    return GetGlobalInputValue(&InpAuxB[studio][index], dirtyMask[index], midi, midiSet);
}

void InpInit(SYNTH_VOICE* svoice) {
    u32 i;
    u32 s;

    if (svoice != NULL) {
        svoice->inpVolume.source[0].midiCtrl = 7;
        svoice->inpVolume.source[0].combine = 0;
        svoice->inpVolume.source[0].scale = 0x10000;
        svoice->inpVolume.source[1].midiCtrl = 11;
        svoice->inpVolume.source[1].combine = 2;
        svoice->inpVolume.source[1].scale = 0x10000;
        svoice->inpVolume.numSource = 2;
        svoice->inpPanning.source[0].midiCtrl = 10;
        svoice->inpPanning.source[0].combine = 0;
        svoice->inpPanning.source[0].scale = 0x10000;
        svoice->inpPanning.numSource = 1;
        svoice->inpSurroundPanning.source[0].midiCtrl = 131;
        svoice->inpSurroundPanning.source[0].combine = 0;
        svoice->inpSurroundPanning.source[0].scale = 0x10000;
        svoice->inpSurroundPanning.numSource = 1;
        svoice->inpPitchBend.source[0].midiCtrl = 128;
        svoice->inpPitchBend.source[0].combine = 0;
        svoice->inpPitchBend.source[0].scale = 0x10000;
        svoice->inpPitchBend.numSource = 1;
        svoice->inpModulation.source[0].midiCtrl = 1;
        svoice->inpModulation.source[0].combine = 0;
        svoice->inpModulation.source[0].scale = 0x10000;
        svoice->inpModulation.numSource = 1;
        svoice->inpPedal.source[0].midiCtrl = 64;
        svoice->inpPedal.source[0].combine = 0;
        svoice->inpPedal.source[0].scale = 0x10000;
        svoice->inpPedal.numSource = 1;
        svoice->inpPortamento.source[0].midiCtrl = 65;
        svoice->inpPortamento.source[0].combine = 0;
        svoice->inpPortamento.source[0].scale = 0x10000;
        svoice->inpPortamento.numSource = 1;
        svoice->inpPreAuxA.numSource = 0;
        svoice->inpReverb.source[0].midiCtrl = 91;
        svoice->inpReverb.source[0].combine = 0;
        svoice->inpReverb.source[0].scale = 0x10000;
        svoice->inpReverb.numSource = 1;
        svoice->inpPreAuxB.numSource = 0;
        svoice->inpPostAuxB.source[0].midiCtrl = 93;
        svoice->inpPostAuxB.source[0].combine = 0;
        svoice->inpPostAuxB.source[0].scale = 0x10000;
        svoice->inpPostAuxB.numSource = 1;
        svoice->inpDoppler.source[0].midiCtrl = 132;
        svoice->inpDoppler.source[0].combine = 0;
        svoice->inpDoppler.source[0].scale = 0x10000;
        svoice->inpDoppler.numSource = 1;
        svoice->inpTremolo.numSource = 0;

        svoice->midiDirtyFlags = 0x1fff;
        svoice->lfoUsedByInput[0] = 0;
        svoice->lfoUsedByInput[1] = 0;
        svoice->timeUsedByInput = 0;
    } else {
        for (s = 0; s < 4; ++s) {
            for (i = 0; i < 4; ++i) {
                InpAuxA[s][i].numSource = 0;
                InpAuxB[s][i].numSource = 0;
            }
        }

        inpResetGlobalMIDIDirtyFlags();
    }
}

u8 InpTranslateExCtrl(u8 ctrl) {
    switch (ctrl) {
    case 0x80:
        ctrl = 0x80;
        break;
    case 0x81:
        ctrl = 0x82;
        break;
    case 0x82:
        ctrl = 0xa0;
        break;
    case 0x83:
        ctrl = 0xa1;
        break;
    case 0x84:
        ctrl = 0x83;
        break;
    case 0x85:
        ctrl = 0x84;
        break;
    case 0x86:
        ctrl = 0xa2;
        break;
    case 0x87:
        ctrl = 0xa3;
        break;
    case 0x88:
        ctrl = 0xa4;
        break;
    }
    return ctrl;
}

u16 InpGetExCtrl(SYNTH_VOICE* svoice, u8 ctrl) {
    u16 v;
    switch (InpTranslateExCtrl(ctrl)) {
    case 160:
        v = (svoice->lfo[0].value << 1) + 0x2000;
        break;
    case 161:
        v = (svoice->lfo[1].value << 1) + 0x2000;
        break;
    default:
        v = svoice->midi != 0xFF ? InpGetMidiCtrl(ctrl, svoice->midi, svoice->midiSet) : 0;
        break;
    }

    return v;
}

void InpSetExCtrl(SYNTH_VOICE* svoice, u8 ctrl, s16 v) {
    v = v < 0 ? 0 : v > 0x3fff ? 0x3fff : v;

    switch (InpTranslateExCtrl(ctrl)) {
    case 161:
    case 160:
        break;
    default:
        if (svoice->midi != 0xFF) {
            InpSetMidiCtrl14(ctrl, svoice->midi, svoice->midiSet, v);
        }
        break;
    }
}

#ifdef __cplusplus
}
#endif
