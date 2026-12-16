#include <musyx_internal.h>
#include <dolphin/os.h>

#ifdef __cplusplus
extern "C" {
#endif

// Streaming of sample data from main memory: the caller's update function fills a ring buffer,
// which is copied to ARAM and played by a voice. A stereo stream is two linked streams.
// Follows the AxioDL MusyX stream.c (via refs/pkmn-colosseum), but this version is older:
// no lastPSFromBuffer, no orgPan/orgSPan, no sndStreamARAMUpdate, and a 4-argument hwFlushStream.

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

static STREAM_INFO streamInfo[64];
static u8 streamCallCnt;
static u8 streamCallDelay;
static u32 nextPublicID;

u32 sndStreamAllocLength(u32 num, u32 flags);
u32 sndStreamActivate(u32 stid);
void sndStreamDeactivate(u32 stid);

void streamInit(void) {
    s32 i;

    streamCallCnt = 0;
    streamCallDelay = 3;
    for (i = 0; i < synthInfo.voiceNum; ++i) {
        streamInfo[i].state = STREAM_STATE_FREE;
    }
    nextPublicID = 0;
}

void streamHandle(void) {
    u32 i;
    u32 cpos;
    u32 len;
    SAMPLE_INFO newsmp;
    STREAM_INFO* si;
    f32 f;

    if (streamCallCnt != 0) {
        --streamCallCnt;
        return;
    }
    streamCallCnt = streamCallDelay;
    si = &streamInfo[0];
    for (i = 0; i < synthInfo.voiceNum; ++i, ++si) {
        switch (si->state) {
        case STREAM_STATE_STARTING:
            newsmp.info = si->frq | 0x40000000;
            newsmp.addr = hwGetStreamPlayBuffer(si->hwStreamHandle);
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
            hwInitSamplePlayback(si->voice, -1, &newsmp, 1, -1, -1, 1, 1);
            f = si->frq / (f32)synthInfo.mixFrq;
            hwSetPitch(si->voice, (u16)(4096.0f * f));
            hwSetVolume(si->voice, 0, 1.0f / 127 * si->vol, si->pan << 16, si->span << 16, 1.0f / 127 * si->auxa,
                        1.0f / 127 * si->auxb);
            hwStart(si->voice, si->studio);
            si->state = STREAM_STATE_PLAYING;
            if (!(si->flags & 0x20000)) {
                hwFlushStream(si->buffer, 0, si->bytes, si->hwStreamHandle);
            }
            break;
        case STREAM_STATE_PLAYING:
            cpos = hwGetPos(si->voice);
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
                                    hwFlushStream(si->buffer, si->last * 2, (cpos - si->last) * 2,
                                                  si->hwStreamHandle);
                                } else {
                                    hwFlushStream(si->buffer, si->last * 2, (si->size - si->last) * 2,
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
                                    hwFlushStream(si->buffer, off, ((cpos + 13) / 14) * 8 - off, si->hwStreamHandle);
                                } else {
                                    hwFlushStream(si->buffer, off, si->bytes - off, si->hwStreamHandle);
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
                                hwFlushStream(si->buffer, si->last * 2, si->bytes - si->last * 2, si->hwStreamHandle);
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
                                hwFlushStream(si->buffer, off, si->bytes - off, si->hwStreamHandle);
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
                                    hwFlushStream(si->buffer, si->last * 2, si->bytes - si->last * 2,
                                                  si->hwStreamHandle);
                                    hwFlushStream(si->buffer, 0, cpos * 2, si->hwStreamHandle);
                                } else {
                                    hwFlushStream(si->buffer, si->last * 2, si->bytes - si->last * 2,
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
                                    hwFlushStream(si->buffer, off, si->bytes - off, si->hwStreamHandle);
                                    hwFlushStream(si->buffer, 0, (cpos / 14) * 8, si->hwStreamHandle);
                                } else {
                                    hwFlushStream(si->buffer, off, si->bytes - off, si->hwStreamHandle);
                                }
                            }
                            si->last = cpos;
                        }
                    } break;
                    }
                }
                if (si->state == STREAM_STATE_PLAYING && !(si->flags & 0x20000) && si->type == STREAM_TYPE_ADPCM) {
                    hwSetStreamLoopPS(si->voice, *(u32*)OSCachedToUncached(si->buffer) >> 24);
                }
            }
            break;
        }
    }
}

void streamCorrectLoops(void) {
}

void streamKill(u32 voice) {
    STREAM_INFO* si;

    si = &streamInfo[voice];
    switch (si->state) {
    case STREAM_STATE_STARTING:
    case STREAM_STATE_PLAYING:
        if (si->state == STREAM_STATE_PLAYING) {
            voiceUnblock(si->voice);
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
        if (streamInfo[i].state != STREAM_STATE_FREE && publicID == streamInfo[i].stid) {
            return i;
        }
    }
    return -1;
}

static void CheckOutputMode(u8* pan, u8* span) {
    if (synthIsMono) {
        *pan = 64;
        *span = 0;
    } else if (!synthHasSurround) {
        *span = 0;
    }
}

static u32 GeneratePublicID(void) {
    u32 id;
    u32 i;

    do {
        if ((id = nextPublicID++) == (u32)-1) {
            id = nextPublicID++;
        }
        for (i = 0; i < 64; ++i) {
            if (streamInfo[i].state != STREAM_STATE_FREE && id == streamInfo[i].stid) {
                break;
            }
        }
    } while (i != 64);

    return id;
}

u32 sndStreamAllocEx(u8 prio, void* buffer, u32 samples, u32 frq, u8 vol, u8 pan, u8 span, u8 auxa, u8 auxb,
                     u8 studio, u32 flags,
                     u32 (*updateFunction)(void* buffer1, u32 len1, void* buffer2, u32 len2, u32 user), u32 user,
                     SND_ADPCMSTREAM_INFO* adpcmInfo) {
    u32 stid;
    u32 i;
    u32 bytes;
    u32 j;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();

    for (i = 0; i < 64; ++i) {
        if (streamInfo[i].state == STREAM_STATE_FREE) {
            break;
        }
    }

    if (i != 64) {
        stid = GeneratePublicID();
        streamInfo[i].stid = stid;
        streamInfo[i].flags = flags;
        bytes = sndStreamAllocLength(samples, flags);
        streamInfo[i].buffer = (s16*)buffer;
        streamInfo[i].size = samples;
        streamInfo[i].bytes = bytes;
        streamInfo[i].updateFunction = updateFunction;
        streamInfo[i].voice = (u32)-1;
        if (flags & 1) {
            if (adpcmInfo != NULL) {
                for (j = 0; j < 8; ++j) {
                    streamInfo[i].adpcmInfo.coefTab[j][0] = adpcmInfo->coefTab[j][0];
                    streamInfo[i].adpcmInfo.coefTab[j][1] = adpcmInfo->coefTab[j][1];
                }
                streamInfo[i].adpcmInfo.numCoef = 8;
            }
            streamInfo[i].type = STREAM_TYPE_ADPCM;
        } else {
            streamInfo[i].type = STREAM_TYPE_PCM16;
        }
        streamInfo[i].frq = frq;
        streamInfo[i].studio = studio;
        streamInfo[i].prio = prio;
        CheckOutputMode(&pan, &span);
        streamInfo[i].vol = vol;
        streamInfo[i].pan = pan;
        streamInfo[i].span = span;
        streamInfo[i].auxa = auxa;
        streamInfo[i].auxb = auxb;
        streamInfo[i].user = user;
        streamInfo[i].nextStreamHandle = (u32)-1;
        streamInfo[i].state = STREAM_STATE_INACTIVE;
        if ((streamInfo[i].hwStreamHandle = hwInitStream(bytes)) != 0xFF) {
            if (!(flags & 0x10000) && !sndStreamActivate(stid)) {
                MUSY_DEBUG("No voice could be allocated for streaming.\n");
                stid = (u32)-1;
            }
        } else {
            MUSY_DEBUG("No ARAM memory could be allocated for streaming.\n");
            stid = (u32)-1;
        }
        if (stid == (u32)-1) {
            streamInfo[i].state = STREAM_STATE_FREE;
        }
    } else {
        stid = (u32)-1;
    }

    hwEnableIrq();
    return stid;
}

u32 sndStreamAllocStereo(u8 prio, void* lBuffer, void* rBuffer, u32 samples, u32 frq, u8 vol, u8 pan, u8 span,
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

    hwDisableIrq();
    if ((stid[0] = sndStreamAllocEx(prio, lBuffer, samples, frq, vol, lPan, span, auxa, auxb, studio, flags,
                                    updateFunction, lUser, adpcmInfoL)) != (u32)-1) {
        if ((stid[1] = sndStreamAllocEx(prio, rBuffer, samples, frq, vol, rPan, span, auxa, auxb, studio, flags,
                                        updateFunction, rUser, adpcmInfoR)) == (u32)-1) {
            sndStreamFree(stid[0]);
            hwEnableIrq();
            return -1;
        }
        streamInfo[GetPrivateIndex(stid[0])].nextStreamHandle = stid[1];
    }
    hwEnableIrq();
    return stid[0];
}

u32 sndStreamAllocLength(u32 num, u32 flags) {
    if (flags & 1) {
        return (((num + 13) / 14) * 8 + 31) & ~31;
    }
    return (num * 2 + 31) & ~31;
}

void sndStreamMixParameter(u32 stid, u8 vol, u8 pan, u8 span, u8 fxvol) {
    u32 i;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        CheckOutputMode(&pan, &span);
        streamInfo[i].vol = vol;
        streamInfo[i].pan = pan;
        streamInfo[i].span = span;
        streamInfo[i].auxa = fxvol;
        streamInfo[i].auxb = 0;
        hwSetVolume(streamInfo[i].voice, 0, 1.0f / 127 * vol, pan << 16, span << 16, 1.0f / 127 * fxvol, 0.0f);
        if (streamInfo[i].nextStreamHandle != (u32)-1) {
            sndStreamMixParameter(streamInfo[i].nextStreamHandle, vol, pan, span, fxvol);
        }
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    hwEnableIrq();
}

void sndStreamFrq(u32 stid, u32 frq) {
    u32 i;
    u16 pitch;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        streamInfo[i].frq = frq;
        if (streamInfo[i].state == STREAM_STATE_PLAYING) {
            pitch = 4096.0f * frq / synthInfo.mixFrq;
            hwSetPitch(streamInfo[i].voice, pitch);
        }
        if (streamInfo[i].nextStreamHandle != 0xFFFFFFFF) {
            sndStreamFrq(streamInfo[i].nextStreamHandle, frq);
        }
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    hwEnableIrq();
}

void sndStreamFree(u32 stid) {
    u32 i;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        sndStreamDeactivate(stid);
        hwExitStream(streamInfo[i].hwStreamHandle);
        if (streamInfo[i].nextStreamHandle != 0xFFFFFFFF) {
            sndStreamFree(streamInfo[i].nextStreamHandle);
        }
        streamInfo[i].state = STREAM_STATE_FREE;
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    hwEnableIrq();
}

u32 sndStreamActivate(u32 stid) {
    u32 i;
    u32 ret = 0;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        if (streamInfo[i].state == STREAM_STATE_INACTIVE) {
            if ((streamInfo[i].voice = voiceBlock(streamInfo[i].prio)) == (u32)-1) {
                MUSY_DEBUG("No voice could be allocated for streaming.\n");
                hwEnableIrq();
                return 0;
            }
            streamInfo[i].last = 0;
            streamInfo[i].state = STREAM_STATE_STARTING;
        } else {
            MUSY_DEBUG("Stream is already active.\n");
        }
        if (streamInfo[i].nextStreamHandle != 0xFFFFFFFF) {
            ret = sndStreamActivate(streamInfo[i].nextStreamHandle);
        } else {
            ret = 1;
        }
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    hwEnableIrq();
    return ret;
}

void sndStreamDeactivate(u32 stid) {
    u32 i;

    MUSY_ASSERT_MSG(sndActive, "Sound system is not initialized.");
    hwDisableIrq();
    i = GetPrivateIndex(stid);
    if (i != (u32)-1) {
        if (streamInfo[i].state == STREAM_STATE_STARTING || streamInfo[i].state == STREAM_STATE_PLAYING) {
            if (streamInfo[i].state == STREAM_STATE_PLAYING) {
                voiceUnblock(streamInfo[i].voice);
            }
            streamInfo[i].state = STREAM_STATE_INACTIVE;
        }
        if (streamInfo[i].nextStreamHandle != 0xFFFFFFFF) {
            sndStreamDeactivate(streamInfo[i].nextStreamHandle);
        }
    } else {
        MUSY_DEBUG("ID is invalid.\n");
    }
    hwEnableIrq();
}

#ifdef __cplusplus
}
#endif
