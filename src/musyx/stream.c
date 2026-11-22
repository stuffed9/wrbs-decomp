#include <musyx_internal.h>
#include <dolphin/os.h>

#ifdef __cplusplus
extern "C" {
#endif

// Streaming of sample data from main memory: the caller's update function fills a ring buffer,
// which is copied to ARAM and played by a voice. A stereo stream is two linked streams.
// Follows the AxioDL MusyX stream.c (via refs/pkmn-colosseum), but this version is older:
// no lastPSFromBuffer, no orgPan/orgSPan, no sndStreamARAMUpdate, and a 4-argument HwFlushStream.

#define STREAM_STATE_FREE 0
#define STREAM_STATE_STARTING 1
#define STREAM_STATE_PLAYING 2
#define STREAM_STATE_INACTIVE 3

#define STREAM_TYPE_PCM16 0
#define STREAM_TYPE_ADPCM 1

typedef struct SNDADPCMinfo {
    u16 numCoef;       // 0x0
    u8 initialPS;      // 0x2
    u8 loopPS;         // 0x3
    s16 loopY0;        // 0x4
    s16 loopY1;        // 0x6
    s16 coefTab[8][2]; // 0x8
} SNDADPCMinfo; // 0x28

typedef struct STREAM_INFO {
    u32 stid;                // 0x0
    u32 flags;               // 0x4
    u8 state;                // 0x8
    u8 type;                 // 0x9
    u32 (*updateFunction)(void* buffer1, u32 len1, void* buffer2, u32 len2, u32 user); // 0xC
    s16* buffer;             // 0x10
    u32 size;                // 0x14
    u32 bytes;               // 0x18
    u32 last;                // 0x1C
    SNDADPCMinfo adpcmInfo;  // 0x20
    u32 voice;               // 0x48
    u32 user;                // 0x4C
    u32 frq;                 // 0x50
    u8 prio;                 // 0x54
    u8 vol;                  // 0x55
    u8 pan;                  // 0x56
    u8 span;                 // 0x57
    u8 auxa;                 // 0x58
    u8 auxb;                 // 0x59
    u8 studio;               // 0x5A
    u8 hwStreamHandle;       // 0x5B
    u32 nextStreamHandle;    // 0x5C
} STREAM_INFO; // 0x60

static STREAM_INFO StreamInfo[64];
static u8 StreamCallCnt;
static u8 StreamCallDelay;
static u32 NextPublicID;

u32 SndStreamAllocLength(u32 num, u32 flags);
u32 SndStreamActivate(u32 stid);
void SndStreamDeactivate(u32 stid);

void StreamInit(void) {
    s32 i;

    StreamCallCnt = 0;
    StreamCallDelay = 3;
    for (i = 0; i < SynthInfo.voiceNum; ++i) {
        StreamInfo[i].state = STREAM_STATE_FREE;
    }
    NextPublicID = 0;
}

void StreamHandle(void) {
    u32 i;
    u32 cpos;
    u32 len;
    SAMPLE_INFO newsmp;
    STREAM_INFO* si;
    f32 f;

    if (StreamCallCnt != 0) {
        --StreamCallCnt;
        return;
    }
    StreamCallCnt = StreamCallDelay;
    si = &StreamInfo[0];
    for (i = 0; i < SynthInfo.voiceNum; ++i, ++si) {
        switch (si->state) {
        case STREAM_STATE_STARTING:
            newsmp.info = si->frq | 0x40000000;
            newsmp.addr = HwGetStreamPlayBuffer(si->hwStreamHandle);
            newsmp.offset = 0;
            newsmp.length = si->size;
            newsmp.loop = 0;
            newsmp.loopLength = si->size;
            si->adpcmInfo.loopPS = si->adpcmInfo.initialPS = *(u8*)si->buffer;
            DCInvalidateRange(si->buffer, 1);
            switch (si->type) {
            case STREAM_TYPE_PCM16:
                newsmp.compType = 2;
                break;
            case STREAM_TYPE_ADPCM:
                newsmp.extraData = &si->adpcmInfo;
                newsmp.compType = 4;
                break;
            }
            HwInitSamplePlayback(si->voice, -1, &newsmp, 1, -1, -1, 1, 1);
            f = si->frq / (f32)SynthInfo.mixFrq;
            HwSetPitch(si->voice, (u16)(4096.0f * f));
            HwSetVolume(si->voice, 0, 1.0f / 127 * si->vol, si->pan << 16, si->span << 16, 1.0f / 127 * si->auxa,
                        1.0f / 127 * si->auxb);
            HwStart(si->voice, si->studio);
            si->state = STREAM_STATE_PLAYING;
            if (!(si->flags & 0x20000)) {
                HwFlushStream(si->buffer, 0, si->bytes, si->hwStreamHandle);
            }
            break;
        case STREAM_STATE_PLAYING:
            cpos = HwGetPos(si->voice);
            if (si->type == STREAM_TYPE_ADPCM) {
                cpos = (cpos / 14) * 14;
            }
            if (si->last != cpos) {
                if (si->last < cpos) {
                    switch (si->type) {
                    case STREAM_TYPE_PCM16:
                        if ((len = si->updateFunction(si->buffer + si->last, cpos - si->last, 0, 0, si->user)) != 0 &&
                            si->state == STREAM_STATE_PLAYING) {
                            cpos = (si->last + len) % si->size;
                            if (!(si->flags & 0x20000)) {
                                if (cpos != 0) {
                                    HwFlushStream(si->buffer, si->last * 2, (cpos - si->last) * 2,
                                                  si->hwStreamHandle);
                                } else {
                                    HwFlushStream(si->buffer, si->last * 2, (si->size - si->last) * 2,
                                                  si->hwStreamHandle);
                                }
                            }
                            si->last = cpos;
                        }
                        break;
                    case STREAM_TYPE_ADPCM: {
                        u32 off = (si->last / 14) * 8;
                        if ((len = si->updateFunction((u8*)si->buffer + off, cpos - si->last, 0, 0, si->user)) != 0 &&
                            si->state == STREAM_STATE_PLAYING) {
                            cpos = (si->last + len) % si->size;
                            if (!(si->flags & 0x20000)) {
                                if (cpos != 0) {
                                    HwFlushStream(si->buffer, off, ((cpos + 13) / 14) * 8 - off, si->hwStreamHandle);
                                } else {
                                    HwFlushStream(si->buffer, off, si->bytes - off, si->hwStreamHandle);
                                }
                            }
                            si->last = cpos;
                        }
                    } break;
                    }
                } else if (cpos == 0) {
                    switch (si->type) {
                    case STREAM_TYPE_PCM16:
                        if ((len = si->updateFunction(si->buffer + si->last, si->size - si->last, 0, 0, si->user)) !=
                                0 &&
                            si->state == STREAM_STATE_PLAYING) {
                            cpos = (si->last + len) % si->size;
                            if (!(si->flags & 0x20000)) {
                                HwFlushStream(si->buffer, si->last * 2, si->bytes - si->last * 2, si->hwStreamHandle);
                            }
                            si->last = cpos;
                        }
                        break;
                    case STREAM_TYPE_ADPCM: {
                        u32 off = (si->last / 14) * 8;
                        if ((len = si->updateFunction((u8*)si->buffer + off, si->size - si->last, 0, 0, si->user)) !=
                                0 &&
                            si->state == STREAM_STATE_PLAYING) {
                            cpos = (si->last + len) % si->size;
                            if (!(si->flags & 0x20000)) {
                                HwFlushStream(si->buffer, off, si->bytes - off, si->hwStreamHandle);
                            }
                            si->last = cpos;
                        }
                    } break;
                    }
                } else {
                    switch (si->type) {
                    case STREAM_TYPE_PCM16:
                        if ((len = si->updateFunction(si->buffer + si->last, si->size - si->last, si->buffer, cpos,
                                                      si->user)) != 0 &&
                            si->state == STREAM_STATE_PLAYING) {
                            cpos = (si->last + len) % si->size;
                            if (!(si->flags & 0x20000)) {
                                if (len > si->size - si->last) {
                                    HwFlushStream(si->buffer, si->last * 2, si->bytes - si->last * 2,
                                                  si->hwStreamHandle);
                                    HwFlushStream(si->buffer, 0, cpos * 2, si->hwStreamHandle);
                                } else {
                                    HwFlushStream(si->buffer, si->last * 2, si->bytes - si->last * 2,
                                                  si->hwStreamHandle);
                                }
                            }
                            si->last = cpos;
                        }
                        break;
                    case STREAM_TYPE_ADPCM: {
                        u32 off = (si->last / 14) * 8;
                        if ((len = si->updateFunction((u8*)si->buffer + off, si->size - si->last, si->buffer, cpos,
                                                      si->user)) != 0 &&
                            si->state == STREAM_STATE_PLAYING) {
                            cpos = (si->last + len) % si->size;
                            if (!(si->flags & 0x20000)) {
                                if (len > si->size - si->last) {
                                    HwFlushStream(si->buffer, off, si->bytes - off, si->hwStreamHandle);
                                    HwFlushStream(si->buffer, 0, (cpos / 14) * 8, si->hwStreamHandle);
                                } else {
                                    HwFlushStream(si->buffer, off, si->bytes - off, si->hwStreamHandle);
                                }
                            }
                            si->last = cpos;
                        }
                    } break;
                    }
                }
                if (si->state == STREAM_STATE_PLAYING && !(si->flags & 0x20000) && si->type == STREAM_TYPE_ADPCM) {
                    HwSetStreamLoopPS(si->voice, *(u32*)OSCachedToUncached(si->buffer) >> 24);
                }
            }
            break;
        }
    }
}

void StreamCorrectLoops(void) {
}

void StreamKill(u32 voice) {
    STREAM_INFO* si;

    si = &StreamInfo[voice];
    switch (si->state) {
    case STREAM_STATE_STARTING:
    case STREAM_STATE_PLAYING:
        if (si->state == STREAM_STATE_PLAYING) {
            VoiceUnblock(si->voice);
        }
        si->state = STREAM_STATE_INACTIVE;
        si->updateFunction(NULL, 0, NULL, 0, si->user);
        break;
    default:
        break;
    }
}

u32 GetPrivateIndex(u32 publicID) {
    u32 i;

    for (i = 0; i < 64; ++i) {
        if (StreamInfo[i].state != STREAM_STATE_FREE && publicID == StreamInfo[i].stid) {
            return i;
        }
    }
    return -1;
}

static void CheckOutputMode(u8* pan, u8* span) {
    if (SynthIsMono) {
        *pan = 64;
        *span = 0;
    } else if (!SynthHasSurround) {
        *span = 0;
    }
}

static u32 GeneratePublicID(void) {
    u32 id;
    u32 i;

    do {
        if ((id = NextPublicID++) == (u32)-1) {
            id = NextPublicID;
            NextPublicID = id + 1;
        }
        for (i = 0; i < 64; ++i) {
            if (StreamInfo[i].state != STREAM_STATE_FREE && id == StreamInfo[i].stid) {
                break;
            }
        }
    } while (i != 64);

    return id;
}

// TODO: structure matches (frame too), but the registers of the parameters rotate: the original keeps prio in r31,
// the StreamInfo base in r30 and flags in r28.
u32 SndStreamAllocEx(u8 prio, void* buffer, u32 samples, u32 frq, u8 vol, u8 pan, u8 span, u8 auxa, u8 auxb,
                     u8 studio, u32 flags,
                     u32 (*updateFunction)(void* buffer1, u32 len1, void* buffer2, u32 len2, u32 user), u32 user,
                     SND_ADPCMSTREAM_INFO* adpcmInfo) {
    u32 stid;
    u32 i;
    u32 bytes;
    u32 j;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();

    for (i = 0; i < 64; ++i) {
        if (StreamInfo[i].state == STREAM_STATE_FREE) {
            break;
        }
    }

    if (i != 64) {
        stid = GeneratePublicID();
        StreamInfo[i].stid = stid;
        StreamInfo[i].flags = flags;
        bytes = SndStreamAllocLength(samples, flags);
        StreamInfo[i].buffer = (s16*)buffer;
        StreamInfo[i].size = samples;
        StreamInfo[i].bytes = bytes;
        StreamInfo[i].updateFunction = updateFunction;
        StreamInfo[i].voice = (u32)-1;
        if (flags & 1) {
            if (adpcmInfo != NULL) {
                for (j = 0; j < 8; ++j) {
                    StreamInfo[i].adpcmInfo.coefTab[j][0] = adpcmInfo->coefTab[j][0];
                    StreamInfo[i].adpcmInfo.coefTab[j][1] = adpcmInfo->coefTab[j][1];
                }
                StreamInfo[i].adpcmInfo.numCoef = 8;
            }
            StreamInfo[i].type = STREAM_TYPE_ADPCM;
        } else {
            StreamInfo[i].type = STREAM_TYPE_PCM16;
        }
        StreamInfo[i].frq = frq;
        StreamInfo[i].studio = studio;
        StreamInfo[i].prio = prio;
        CheckOutputMode(&pan, &span);
        StreamInfo[i].vol = vol;
        StreamInfo[i].pan = pan;
        StreamInfo[i].span = span;
        StreamInfo[i].auxa = auxa;
        StreamInfo[i].auxb = auxb;
        StreamInfo[i].user = user;
        StreamInfo[i].nextStreamHandle = (u32)-1;
        StreamInfo[i].state = STREAM_STATE_INACTIVE;
        if ((StreamInfo[i].hwStreamHandle = HwInitStream(bytes)) != 0xFF) {
            if (!(flags & 0x10000) && !SndStreamActivate(stid)) {
                MUSY_DEBUG("No voice could be allocated for streaming.\n");
                stid = (u32)-1;
            }
        } else {
            MUSY_DEBUG("No ARAM memory could be allocated for streaming.\n");
            stid = (u32)-1;
        }
        if (stid == (u32)-1) {
            StreamInfo[i].state = STREAM_STATE_FREE;
        }
    } else {
        stid = (u32)-1;
    }

    HwEnableIrq();
    return stid;
}

u32 SndStreamAllocStereo(u8 prio, void* lBuffer, void* rBuffer, u32 samples, u32 frq, u8 vol, u8 pan, u8 span,
                         u8 auxa, u8 auxb, u8 studio, u32 flags,
                         u32 (*updateFunction)(void* buffer1, u32 len1, void* buffer2, u32 len2, u32 user),
                         u32 lUser, u32 rUser, SND_ADPCMSTREAM_INFO* adpcmInfoL, SND_ADPCMSTREAM_INFO* adpcmInfoR) {
    u32 stid[2];
    s16 rPan;
    s16 lPan;

    lPan = pan - 64;
    lPan = lPan < 0 ? 0 : lPan > 127 ? 127 : lPan;
    rPan = pan + 64;
    rPan = rPan < 0 ? 0 : rPan > 127 ? 127 : rPan;

    HwDisableIrq();
    if ((stid[0] = SndStreamAllocEx(prio, lBuffer, samples, frq, vol, lPan, span, auxa, auxb, studio, flags,
                                    updateFunction, lUser, adpcmInfoL)) != (u32)-1) {
        if ((stid[1] = SndStreamAllocEx(prio, rBuffer, samples, frq, vol, rPan, span, auxa, auxb, studio, flags,
                                        updateFunction, rUser, adpcmInfoR)) == (u32)-1) {
            SndStreamFree(stid[0]);
            HwEnableIrq();
            return -1;
        }
        StreamInfo[GetPrivateIndex(stid[0])].nextStreamHandle = stid[1];
    }
    HwEnableIrq();
    return stid[0];
}

u32 SndStreamAllocLength(u32 num, u32 flags) {
    if (flags & 1) {
        return (((num + 13) / 14) * 8 + 31) & ~31;
    }
    return (num * 2 + 31) & ~31;
}

void SndStreamMixParameter(u32 stid, u8 vol, u8 pan, u8 span, u8 fxvol) {
    u32 i;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        CheckOutputMode(&pan, &span);
        StreamInfo[i].vol = vol;
        StreamInfo[i].pan = pan;
        StreamInfo[i].span = span;
        StreamInfo[i].auxa = fxvol;
        StreamInfo[i].auxb = 0;
        HwSetVolume(StreamInfo[i].voice, 0, 1.0f / 127 * vol, pan << 16, span << 16, 1.0f / 127 * fxvol, 0.0f);
        if (StreamInfo[i].nextStreamHandle != (u32)-1) {
            SndStreamMixParameter(StreamInfo[i].nextStreamHandle, vol, pan, span, fxvol);
        }
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    HwEnableIrq();
}

void SndStreamFrq(u32 stid, u32 frq) {
    u32 i;
    u16 pitch;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        StreamInfo[i].frq = frq;
        if (StreamInfo[i].state == STREAM_STATE_PLAYING) {
            pitch = 4096.0f * frq / SynthInfo.mixFrq;
            HwSetPitch(StreamInfo[i].voice, pitch);
        }
        if (StreamInfo[i].nextStreamHandle != 0xFFFFFFFF) {
            SndStreamFrq(StreamInfo[i].nextStreamHandle, frq);
        }
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    HwEnableIrq();
}

void SndStreamFree(u32 stid) {
    u32 i;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        SndStreamDeactivate(stid);
        HwExitStream(StreamInfo[i].hwStreamHandle);
        if (StreamInfo[i].nextStreamHandle != 0xFFFFFFFF) {
            SndStreamFree(StreamInfo[i].nextStreamHandle);
        }
        StreamInfo[i].state = STREAM_STATE_FREE;
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    HwEnableIrq();
}

u32 SndStreamActivate(u32 stid) {
    u32 i;
    u32 ret = 0;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        if (StreamInfo[i].state == STREAM_STATE_INACTIVE) {
            if ((StreamInfo[i].voice = VoiceBlock(StreamInfo[i].prio)) == (u32)-1) {
                MUSY_DEBUG("No voice could be allocated for streaming.\n");
                HwEnableIrq();
                return 0;
            }
            StreamInfo[i].last = 0;
            StreamInfo[i].state = STREAM_STATE_STARTING;
        } else {
            MUSY_DEBUG("Stream is already active.\n");
        }
        if (StreamInfo[i].nextStreamHandle != 0xFFFFFFFF) {
            ret = SndStreamActivate(StreamInfo[i].nextStreamHandle);
        } else {
            ret = 1;
        }
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    HwEnableIrq();
    return ret;
}

void SndStreamDeactivate(u32 stid) {
    u32 i;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    HwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        if (StreamInfo[i].state == STREAM_STATE_STARTING || StreamInfo[i].state == STREAM_STATE_PLAYING) {
            if (StreamInfo[i].state == STREAM_STATE_PLAYING) {
                VoiceUnblock(StreamInfo[i].voice);
            }
            StreamInfo[i].state = STREAM_STATE_INACTIVE;
        }
        if (StreamInfo[i].nextStreamHandle != 0xFFFFFFFF) {
            SndStreamDeactivate(StreamInfo[i].nextStreamHandle);
        }
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    HwEnableIrq();
}

#ifdef __cplusplus
}
#endif
