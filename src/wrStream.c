#include <dolphin.h>
#include <string.h>
#include <musyx.h>
#include <wr/debugprint.h>
#include <wr/wrSound.h>
#include <wr/wrStream.h>

// Music/voice streaming from disc through a MusyX stereo stream.
// The file is either 4-bit ADPCM (decoded here) or raw 16-bit PCM, and is read in blocks
// into two double-buffered output areas.

// Stream flags
#define STREAM_BUF_L 0x1      // which buffer channel 0 is playing from (bit 1: channel 1)
#define STREAM_NEED_L 0x4     // channel 0 needs its next block (bit 3: channel 1)
#define STREAM_NEED_BOTH 0xC
#define STREAM_ADPCM 0x10
#define STREAM_LOOP 0x20
#define STREAM_NO_READ 0x40   // TODO: unknown, PCM streams stop requesting blocks while set
#define STREAM_FILE_OPEN 0x80
#define STREAM_READING 0x100  // a DVD read is in flight
#define STREAM_ENDING 0x200
#define STREAM_FINISHED 0x600 // StreamDeactivate sets it, StreamAlloc starts with it

// StreamOpen flags
#define STREAM_OPEN_PRELOAD 0x2000

typedef struct AdpHistory {
    s32 h1;
    s32 h2;
} AdpHistory;

typedef struct AudioStream {
    u8 sndBufL[0xA00];            // 0x0, MusyX stream buffers
    u8 sndBufR[0xA00];            // 0xA00
    u8 pcm[2][2][0x3800];         // 0x1400, [buffer][channel]
    u8 adpBuf[0x2000];            // 0xF400
    AdpHistory hist[2];           // 0x11400
    DVDFileInfo fileInfo;         // 0x11410
    u32 fileStart;                // 0x1144C
    u32 fileLength;               // 0x11450
    volatile u32 flags;           // 0x11454
    u32 sndStreamId;              // 0x11458
    u32 playPos[2];               // 0x1145C, bytes into the playing buffer
    u32 filePos;                  // 0x11464
    s32 readSize;                 // 0x11468, size of the read in flight, negated for the last one
    u32 readDstOffset;            // 0x1146C
    u32 decodeOutOffset;          // 0x11470, TODO: set from AdpDecodeStereo's sample count but used as a byte offset
    u8 volume;                    // 0x11474
} AudioStream;

static AudioStream* StreamState;
extern u32 SoundMode;

void StreamCopyChannelSamples(AudioStream* s, void* dest, u32 samples, u32 channel) {
    u32 pos;
    u32 bufIdx;
    int n;

    samples *= 2; // now in bytes
    n = samples;
    bufIdx = (s->flags >> channel) & 1;
    pos = s->playPos[channel];
    if (pos + samples >= 0x3800) {
        n = 0x3800 - pos;
    }
    if (n > 0) {
        memcpy(dest, s->pcm[bufIdx][channel] + pos, n);
    }
    pos += n;
    samples -= n;
    dest = (u8*)dest + n;
    if (pos >= 0x3800) {
        s->flags ^= 1 << channel;
        s->flags |= 4 << channel;
        pos = samples;
        bufIdx ^= 1;
        if (samples != 0) {
            memcpy(dest, s->pcm[bufIdx][channel], samples);
        }
        StreamRequestNextBlock();
    }
    s->playPos[channel] = pos;
}

u32 StreamSndUpdateCallback(void* buffer1, u32 len1, void* buffer2, u32 len2, u32 user) {
    u32 channel = user & 1;
    AudioStream* s = (AudioStream*)(user & ~1);

    StreamCopyChannelSamples(s, buffer1, len1, channel);
    if (buffer2 != NULL) {
        StreamCopyChannelSamples(s, buffer2, len2, channel);
    }
    return len1 + len2;
}

void StreamAlloc(u8 volume) {
    u32 prevMode;

    if (StreamState != NULL) {
        OSFreeToHeap(__OSCurrHeap, StreamState);
    }
    StreamState = OSAllocFromHeap(__OSCurrHeap, sizeof(AudioStream));
    if (StreamState != NULL) {
        memset(StreamState, 0, sizeof(AudioStream));
        StreamState->flags = -1;
        StreamState->sndStreamId = -1;
        prevMode = SoundMode;
        SetSoundOutputMode(0x80);
        StreamState->sndStreamId = SndStreamAllocStereo(0xFF, StreamState->sndBufL, StreamState->sndBufR, 0x500, 48000,
                                                      volume, 0x40, 0, 0, 0, 0, 0x10000, StreamSndUpdateCallback,
                                                      (u32)StreamState, (u32)StreamState | 1, NULL, NULL);
        SetSoundOutputMode(prevMode + 0x7F);
        if (StreamState->sndStreamId != -1) {
            StreamState->flags = STREAM_FINISHED;
        }
    }
}

void SetStreamVolume(s32 volume) {
    if (StreamState != NULL && StreamState->flags != -1) {
        StreamState->volume = volume;
        if (!(StreamState->flags & STREAM_ADPCM) && volume < 0) {
            SndStreamMixParameter(StreamState->sndStreamId, -volume, 0x40, 0, 0);
        }
    }
}

// The callers convert the volume to u8 at the call (AudioSettingsUpdate, and 1080's caller), so volume is a u8.
// TODO: vol and size are guesses: the plainest locals that match (a u8 volume passed straight to SetStreamVolume
// drops a copy and stores it before the conversion).
void StreamOpen(char* path, u32 offset, u32 length, u32 flags, u8 volume, u32 frequency) {
    u32 size;
    s32 vol;

    if (StreamState != NULL && StreamState->flags != -1) {
        if (StreamState->flags & STREAM_FILE_OPEN) {
            DVDCancel(&StreamState->fileInfo.cb);
            DVDClose(&StreamState->fileInfo);
        }
        if (!DVDOpen(path, &StreamState->fileInfo)) {
            StreamState->flags = -1;
            return;
        }
        StreamState->fileInfo.cb.userData = StreamState;
        memset(StreamState, 0, 0x1400);
        size = sizeof(StreamState->pcm);
        memset(StreamState->pcm, 0, size);
        StreamState->playPos[1] = 0;
        StreamState->playPos[0] = 0;
        StreamState->filePos = 0;
        StreamState->fileLength = length;
        StreamState->fileStart = offset;
        StreamState->flags = flags | STREAM_FILE_OPEN;
        if (StreamState->fileLength == 0) {
            StreamState->fileLength = StreamState->fileInfo.length;
        }
        AdpResetHistory(&StreamState->hist[0]);
        AdpResetHistory(&StreamState->hist[1]);
        vol = volume;
        SetStreamVolume(vol);
        if (flags & STREAM_OPEN_PRELOAD) {
            StreamState->flags |= STREAM_NEED_BOTH;
            StreamRequestNextBlock();
            while (StreamState->flags & STREAM_READING) {
            }
            StreamState->flags |= 0xF;
            StreamRequestNextBlock();
            while (StreamState->flags & STREAM_READING) {
            }
        } else {
            StreamState->flags &= ~3;
            StreamState->flags |= STREAM_NEED_BOTH;
            StreamRequestNextBlock();
        }
        SndStreamFrq(StreamState->sndStreamId, frequency);
    }
}

void StreamActivate(void) {
    if (StreamState != NULL && StreamState->flags != -1) {
        StreamState->flags &= ~STREAM_FINISHED;
        SndStreamActivate(StreamState->sndStreamId);
    }
}

void StreamAdpReadCallback(s32 result, DVDFileInfo* fileInfo) {
    AudioStream* s = fileInfo->cb.userData;
    s32 size;
    int done = 0;
    BOOL enabled;
    int bufIdx = !(s->flags & STREAM_BUF_L);
    int remaining;

    size = s->readSize;
    if (result != -1) {
        enabled = OSDisableInterrupts();
        if (size < 0) {
            size = -size;
            done = 1;
        }
        s->decodeOutOffset = AdpDecodeStereo(s->hist, s->adpBuf + s->readDstOffset, size,
                                           (s16*)(s->pcm[bufIdx][0] + s->decodeOutOffset),
                                           (s16*)(s->pcm[bufIdx][1] + s->decodeOutOffset), s->volume);
        if (size != 0) {
            if (size == 0x2000) {
                done = 1;
            }
            s->filePos += size;
            if (s->filePos >= s->fileLength) {
                remaining = 0x2000 - size;
                if (s->flags & STREAM_LOOP) {
                    AdpResetHistory(&s->hist[0]);
                    AdpResetHistory(&s->hist[1]);
                    s->filePos = remaining;
                    s->readSize = -remaining;
                    if (remaining != 0) {
                        s->readDstOffset = size;
                        DVDReadAsyncPrio(&s->fileInfo, s->adpBuf + size, remaining, s->fileStart,
                                         StreamAdpReadCallback, 2);
                    }
                } else {
                    done = 1;
                    memset(s->adpBuf + size, 0, remaining);
                    AdpDecodeStereo(s->hist, s->adpBuf + size, remaining, (s16*)s->pcm[bufIdx][0],
                                    (s16*)(StreamState->pcm[bufIdx][1]), 0);
                }
            }
        }
        if (done) {
            s->flags &= ~STREAM_READING;
            s->flags &= ~STREAM_NEED_BOTH;
        }
        OSRestoreInterrupts(enabled);
    }
}

// The loop re-read uses StreamAdpReadCallback, as in the original (probably a copy-paste bug)
void StreamPcmReadCallback(s32 result, DVDFileInfo* fileInfo) {
    AudioStream* s = fileInfo->cb.userData;
    s32 size;
    int done = 0;
    BOOL enabled;
    int bufIdx = !(s->flags & STREAM_BUF_L);
    int remaining;

    size = s->readSize;
    if (result != -1) {
        enabled = OSDisableInterrupts();
        if (size < 0) {
            size = -size;
            done = 1;
        }
        memcpy(s->pcm[bufIdx][1] + s->readDstOffset, s->pcm[bufIdx][0] + s->readDstOffset, size);
        if (size != 0) {
            if (size == sizeof(s->pcm[0][0])) {
                done = 1;
            }
            s->filePos += size;
            if (s->filePos >= s->fileLength) {
                remaining = sizeof(s->pcm[0][0]) - size;
                if (s->flags & STREAM_LOOP) {
                    s->filePos = remaining;
                    s->readSize = -remaining;
                    if (remaining != 0) {
                        DVDReadAsyncPrio(&s->fileInfo, s->pcm[bufIdx][0] + size, remaining, s->fileStart,
                                         StreamAdpReadCallback, 2);
                        s->readDstOffset = size;
                    }
                } else {
                    done = 1;
                    memset(s->pcm[bufIdx][0] + size, 0, remaining);
                    memset(s->pcm[bufIdx][1] + size, 0, remaining);
                }
            }
        }
        if (done) {
            s->flags &= ~STREAM_READING;
            s->flags &= ~STREAM_NEED_BOTH;
        }
        OSRestoreInterrupts(enabled);
    }
}

void StreamRequestNextBlock(void) {
    BOOL enabled;
    u32 bufIdx;
    int size;

    if (StreamState == NULL || StreamState->flags == -1) {
        return;
    }
    enabled = OSDisableInterrupts();
    bufIdx = !(StreamState->flags & 1);
    if ((StreamState->flags & STREAM_NEED_BOTH) == STREAM_NEED_BOTH) {
        if (!(StreamState->flags & STREAM_READING)) {
            StreamState->decodeOutOffset = 0;
            StreamState->readDstOffset = 0;
            StreamState->readSize = 0;
            memset(StreamState->pcm[bufIdx][0], 0, 0x3800);
            memset(StreamState->pcm[bufIdx][1], 0, 0x3800);
            if (StreamState->flags & STREAM_ADPCM) {
                size = 0x2000;
                if (StreamState->filePos + 0x2000 >= StreamState->fileLength) {
                    size = StreamState->fileLength - StreamState->filePos;
                }
                if (size != 0) {
                    StreamState->readSize = size;
                    StreamState->flags |= STREAM_READING;
                    DVDReadAsyncPrio(&StreamState->fileInfo, StreamState->adpBuf, size,
                                     StreamState->fileStart + StreamState->filePos, StreamAdpReadCallback, 2);
                } else {
                    StreamState->flags &= ~STREAM_NEED_BOTH;
                }
            } else if (!(StreamState->flags & STREAM_NO_READ)) {
                size = 0x3800;
                if (StreamState->filePos + 0x3800 >= StreamState->fileLength) {
                    size = StreamState->fileLength - StreamState->filePos;
                }
                if (size > 0) {
                    StreamState->readSize = size;
                    StreamState->flags |= STREAM_READING;
                    DVDReadAsyncPrio(&StreamState->fileInfo, StreamState->pcm[bufIdx][0], size,
                                     StreamState->fileStart + StreamState->filePos, StreamPcmReadCallback, 2);
                } else {
                    if (StreamState->flags & STREAM_ENDING) {
                        StreamState->flags |= STREAM_FINISHED;
                    } else {
                        StreamState->flags |= STREAM_ENDING;
                    }
                    StreamState->flags &= ~STREAM_NEED_BOTH;
                }
            }
        } else {
            memset(StreamState->pcm[bufIdx][0], 0, 0x3800);
            memset(StreamState->pcm[bufIdx][1], 0, 0x3800);
            memset(StreamState->pcm[bufIdx ^ 1][0], 0, 0x3800);
            memset(StreamState->pcm[bufIdx ^ 1][1], 0, 0x3800);
        }
    }
    OSRestoreInterrupts(enabled);
}

BOOL IsStreamFinished(void) {
    if (StreamState == NULL || StreamState->flags == -1) {
        return TRUE;
    }
    if ((StreamState->flags & STREAM_FINISHED) == STREAM_FINISHED) {
        return TRUE;
    }
    if (StreamState->flags & STREAM_LOOP) {
        return FALSE;
    }
    return FALSE;
}

void StreamDeactivate(void) {
    if (StreamState != NULL && StreamState->flags != -1) {
        SndStreamDeactivate(StreamState->sndStreamId);
        StreamState->flags |= STREAM_FINISHED;
    }
}

void StreamFree(void) {
    if (StreamState != NULL) {
        if (StreamState->flags != -1) {
            SndStreamFree(StreamState->sndStreamId);
            if (StreamState->flags & STREAM_FILE_OPEN) {
                DVDCancel(&StreamState->fileInfo.cb);
                DVDClose(&StreamState->fileInfo);
            }
        }
        OSFreeToHeap(__OSCurrHeap, StreamState);
    }
    StreamState = NULL;
}

// ADPCM coefficient pair for a predictor index, then the filtered sample
s32 AdpPredict(s16 predictor, s32 h1, s32 h2) {
    s16 c1;
    s16 c2;
    s32 sum;

    switch (predictor) {
    case 0:
        c1 = 0;
        c2 = 0;
        break;
    case 1:
        c1 = 60;
        c2 = 0;
        break;
    case 2:
        c1 = 115;
        c2 = -52;
        break;
    case 3:
        c1 = 98;
        c2 = -55;
        break;
    }
    sum = (c1 * h1 + c2 * h2 + 32) >> 6;
    if (sum < -0x200000) {
        return -0x200000;
    }
    if (sum > 0x1FFFFF) {
        sum = 0x1FFFFF;
    }
    return sum;
}

s16 AdpClampSample(s32 sample) {
    s32 s = sample >> 6;
    if (s < -0x8000) {
        return -0x8000;
    }
    if (s > 0x7FFF) {
        return 0x7FFF;
    }
    return s;
}

void AdpResetHistory(AdpHistory* hist) {
    memset(hist, 0, sizeof(AdpHistory));
}

// Decodes one nibble of a frame: the header byte has the scale in its low half and the predictor in its high half
static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {
    s16 shift = header & 0xF;
    s16 pred = header >> 4;
    s32 sample = AdpPredict(pred, hist->h1, hist->h2);
    s16 out;
    s16 clamped;

    nibble = (s16)(nibble << 12) >> shift;
    sample = (nibble << 6) + sample;
    clamped = AdpClampSample(sample);
    out = (volume * clamped) >> 8;
    hist->h2 = hist->h1;
    hist->h1 = sample;
    return out;
}

// Decodes size bytes (32-byte frames of 28 stereo sample pairs) and returns the number of samples
// TODO: registers only (5 lines): the right channel's header byte loads straight into header (lbz r23;
// extsb r23, r23) where the original loads into r0 and sign-extends into another register (lbz r0; extsb r23, r0),
// which also swaps r0 and r3 on the high nibble's load. The print of both headers gives the left channel that shape
// (7 to 5): its `(u8)frame[0]` makes the load an IR common subexpression, extended into header, the named int, as in
// the original. The original's `lbz r0; extsb rN, r0` into a saved register is in no other function of the game.
// What the original needs, from mwcc_explain replays (2026-12-06 and 2026-12-10):
// 1. The shape: the byte already in a register when it is extended. Three ways give it (see types-and-arguments.md):
//    an IR CSE of the load (the print); an s8 local that the IR doesn't propagate, `b = frame[0]; header = b;` with b
//    read again in the block or a volatile frame (left channel exact, 5 without the print); an s16 step that the
//    post-colouring peephole folds, an s16 helper parameter or `header = (s16)frame[n]` (both channels, 50).
//    For the right channel each of them moves every saved register (47 to 52), and so did a second byte local.
// 2. The right load numbered after the right data byte's extsb, i.e. created later in code generation: `(s16)frame[1]`
//    passed straight to the helper's int header does it (an inline's argument temps are set last parameter first, so
//    after the nibble), and gives the r0/r3 order. A load into a variable (b, an IR CSE) is numbered too early.
// 3. One more neighbour for the right channel's extended header. With 1 (b, volatile) and 2 together, every
//    instruction matches and the replay needs only the left header live until the right one is extended, with no use
//    of it in the asm; a dead carry of header after the right call kept it live through the whole channel (degree 31
//    to 64, no change). On the print source, `DEBUG_PRINT("right %02x %d\n", (u8)frame[1], header >> 4);` after
//    `header = frame[1]` gives the degree and every saved register, but leaves the r0/r3 swap (5).
// 4. (2026-12-10) 2 can also come from the data byte: a named local is numbered below an IR CSE temp. With
//    `data = frame[i + 4]; DEBUG_PRINT("right %02x %02x\n", (u8)data, (u8)frame[1]); header = frame[1];` and
//    `data >> 4` passed, every volatile register matches and only the saved registers rotate (50), which 3 fixes.
//    On that source mwcc_whatif finds one decision that gives a match: keeping the copy that the right nibble's
//    `(s32)nibble` after AdpPredict becomes (the backend's constant propagation turns an extsh of an extsh'd value
//    into a mr, which copy propagation then removes). A nested inline taking the nibble as an assigned int parameter
//    keeps the copy and gives every saved register with an `s8 data`, but `data >> 4` (no memory read) then moves
//    below the call into its one read (11). Also no better: the s16 route (constant propagation replaces the header
//    variable with the extsb's temp), `p = frame + 1; header = *p++;` (an addi stays), a print inside the helper.
// Tried, no better (spellings in variants/wrStream/AdpDecodeStereo.py): s8/u8/s16/s32/u32/long header and casts on
// the loads (s8, char, s16, int, u8 frame), every declaration order, rewrite_search, print_probe; helper header as
// s8/char/u8/s16, read twice or through a local, a pointer to the header byte, shift and pred as parameters, either
// parameter order, a 4-bit bitfield header struct (by pointer, by value or as fields), header passed directly; s8 b
// with every type and place and read through casts (the IR propagates it when read once in its block); `header = b =
// frame[0]` (keeps b, 52); a data byte local alone; prints at other places and inside the helper; empty checks on header
// (`if ((header >> 4) > 12) { if (StreamState != NULL) {} }`, dropped by the IR). Earlier: s16/s32/s8 pred, the orders
// of shift and pred, an out pointer, a two-level helper per data byte, h1/h2 locals, the helper written out in the loop.
int AdpDecodeStereo(AdpHistory* hist, u8* src, int size, s16* outL, s16* outR, u8 volume) {
    int off;
    int count;
    s8* frame;
    int i;
    int header;
    s16 buf[28]; // unused, needed for the stack frame size (one frame's samples of a channel?)

    for (off = 0, count = 0; off < size; off += 32) {
        frame = (s8*)(src + off);
        for (i = 0; i < 28; i++) {
            DEBUG_PRINT("headers %02x %02x\n", (u8)frame[0], (u8)frame[1]);
            header = frame[0];
            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);
            header = frame[1];
            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);
            count++;
        }
    }
    return count;
}
