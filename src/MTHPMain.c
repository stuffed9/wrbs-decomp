#include <dolphin.h>
#include <string.h>
#include "placeholder.h"
#include <wr/MTHPMain.h>
#include <wr/THPDraw.h>
#include <wr/wrIntroMovie.h>
#include <version.h>

// The movie player, built on the early THP decoder library. The .mvm files are not standard THP
// (see docs/MVM movie format.md): a small header, a frame table and baseline JPEG frames.

// TODO: MTHPAdvanceFrameAndDecode calls MTHPDecodeCurrentFrame (11 statements, defined above it) with a bl.
// This pragma matches that, as in wrSetCourse, but it is a deduction: no other call in the file tells.
// `-inline noauto` matches the same, and no compiler version or flag explains the PAD_STACK(8)s.
#pragma auto_inline off

#define MOVIE_LOOP 0x01
#define MOVIE_DRAW_LOWER 0x04 // draw 0x28 pixels lower
#define MOVIE_MANUAL_START 0x80 // don't start playing when the first frame is buffered

#define MOVIE_STREAM_BUFFERS 20

// fabricated: the original asserts used __LINE__, and from the demo on the file had 7 lines more before the later ones
#if VERSION >= VERSION_DEMO
#define VERSION_LINE(line) ((line) + 7)
#else
#define VERSION_LINE(line) (line)
#endif

typedef struct THPFileInfo THPFileInfo;

typedef struct MvmFrame {
    u32 offset;
    u32 size;
} MvmFrame;

typedef struct MvmHeader {
    u32 frameCount; // 0x0
    s32 fps; // 0x4
    u32 width; // 0x8
    u32 height; // 0xC
    MvmFrame frames[]; // 0x10
} MvmHeader;

typedef struct MTHPDecodeDesc {
    s32 unk0; // 0x0
    u16 width; // 0x4
    u16 height; // 0x6
    u8 sampling; // 0x8, 4 = 4:2:0
} MTHPDecodeDesc;

typedef struct MTHPFrameSize {
    u16 width; // 0x0
    u16 height; // 0x2
    u8 unk4; // 0x4
} MTHPFrameSize;

typedef struct MTHPTextureSet {
    u8* y; // 0x0
    u8* u; // 0x4
    u8* v; // 0x8
} MTHPTextureSet;

typedef struct MTHPPlayer {
    u32 numFrames; // 0x00
    u32 width; // 0x04
    u32 height; // 0x08
    void** frameBufs; // 0x0C, one buffer per ring slot
    u32* bufFrame; // 0x10, the frame held by each ring slot
    MTHPTextureSet tex[2]; // 0x14
    MvmHeader* header; // 0x2C
    OSTime lastTime; // 0x30
    u8 unk38[8];
    s32 loop; // 0x40
    s32 streaming; // 0x44
    s32 hasFrame; // 0x48
    s32 texIdx; // 0x4C
    u8 flags; // 0x50
    u32 nextFrame; // 0x54, next frame to read
    u32 curFrame; // 0x58
    u32 readIdx; // 0x5C, ring slot of the oldest buffered frame
    u32 fillIdx; // 0x60, ring slot of the next read
    THPFileInfo* decodeWork; // 0x64
    MTHPDecodeDesc desc; // 0x68
    MTHPFrameSize frameSize; // 0x74
    u8 unk7C[0x14];
    DVDFileInfo file; // 0x90
    u32 maxFrameSize; // 0xCC
    u32 numBuffers; // 0xD0
    s32 numReady; // 0xD4
    s32 readPending; // 0xD8
    f32 compression; // 0xDC
    s32 playing; // 0xE0
    u8 unkE4[4];
} MTHPPlayer;

void THPInit(void);
s32 THPCalcDecodeWorkSize(MTHPDecodeDesc* desc, u16 height);
THPFileInfo* THPVideoDecode(MTHPFrameSize* size, s32* status, THPFileInfo* work, void* data, MTHPDecodeDesc* desc);
void THPDecompress640x480(THPFileInfo* work, u8* y, u8* u, u8* v);
void THPDecompress512x448(THPFileInfo* work, u8* y, u8* u, u8* v);

static char MovieRequestPath[0x20];
static MTHPPlayer Movie;

s32 MovieState = -1;
s32 MovieRequestedState = -1;

// Globals in .sbss are laid out in reverse declaration order.
volatile s32 MovieCancelDone;
s32 lbl_80691DF4; // fabricated: nothing uses these 4 bytes
u8 MovieFlags;
u8 MovieRequestedFlags;
char* THP_OpenedTHPFileName;
s32 MovieBufferSize;
void* MovieBuffer;
s32 MovieFileOpen;

void THPMovieRequestStateMachineUnused(void) {
    switch (MovieState) {
    case 0:
        MovieFlags = MovieRequestedFlags;
        LoadTPHMovie(MovieRequestPath, MovieFlags);
        MovieState = 1;
        break;
    case 1:
        if (MovieFlags & MOVIE_MANUAL_START) {
            if (IsTHPMovieReadyToStart()) {
                StartTHPMoviePlayback();
                MovieState = 2;
            }
        } else if (HasTHPMovieDecodedFrame()) {
            MovieState = 2;
        }
        break;
    case 2:
        if (MovieRequestedState != -1) {
            StopTHPMovieReadsAndPlayback();
            MovieState = 3;
        }
        break;
    case 3:
        if (IsTHPMovieReadIdle()) {
            StopTHPVideoAndFree();
            MovieState = MovieRequestedState;
            MovieRequestedState = -1;
        }
        break;
    case 4:
        if (MovieRequestedState != -1) {
            MovieState = MovieRequestedState;
            MovieRequestedState = -1;
        }
        break;
    }
}

void OnTHPMoviePartLoaded(s32 result, DVDFileInfo* fileInfo) {
    if (result >= 0) {
        MTHPSetStreaming(&Movie, 1);
        MovieBufferSize = MTHPCalcNeedMemory(&Movie);
        MovieBuffer = OSAlloc(MovieBufferSize);
        MTHPSetBuffer(&Movie, MovieBuffer);
        MTHPSetLoop(&Movie, Movie.flags & MOVIE_LOOP);
        MTHPResetPlaybackState(&Movie);
    }
}

void OnTHPMovieFrameTableLoaded(s32 result, DVDFileInfo* fileInfo) {
    if (result >= 0) {
        if (!MTHPOpen(&Movie, THP_OpenedTHPFileName)) {
            OSPanic(__FILE__, 162, "MTHPOpen returned FALSE\n");
        }
#if VERSION == VERSION_PAL
        // PAL plays the menu movies at 25 frames a second
        if (!(Movie.flags & MOVIE_DRAW_LOWER)) {
            Movie.header->fps = 25;
        }
#endif
        DVDSeekAsyncPrio(&Movie.file, Movie.header->frames[0].offset, OnTHPMoviePartLoaded, 2);
    }
}

void OnTHPMovieHeaderLoaded(s32 result, DVDFileInfo* fileInfo) {
    u8 rawBuf[0x20 + 0x1F];
    u8* buf = (u8*)OSRoundUp32B(rawBuf);
    memcpy(buf, Movie.header, 0x20);
    OSFree(Movie.header);
    Movie.header = NULL;
    if (result >= 0) {
        MvmHeader* hdr = (MvmHeader*)buf;
        Movie.header = OSAlloc(hdr->frames[0].offset);
        DVDReadAsyncPrio(&Movie.file, Movie.header, hdr->frames[0].offset, 0, OnTHPMovieFrameTableLoaded, 2);
    }
}

void LoadTPHMovie(char* path, u8 flags) {
    PAD_STACK(0x48); // TODO: unknown, 0x48 bytes of locals in the original
    if (Movie.header != NULL) {
        OSFree(Movie.header);
        Movie.header = NULL;
    }
    if (MovieBuffer != NULL) {
        OSFree(MovieBuffer);
        MovieBuffer = NULL;
    }
    MovieFinished = FALSE;
    MovieFileOpen = TRUE;
    if (!DVDOpen(path, &Movie.file)) {
        OSPanic(__FILE__, VERSION_LINE(218), "Movie file not found!!\n");
    }
    THP_OpenedTHPFileName = path;
    Movie.flags = flags;
    Movie.header = OSAlloc(0x20);
    DVDReadAsyncPrio(&Movie.file, Movie.header, 0x20, 0, OnTHPMovieHeaderLoaded, 2);
}

void StartTHPMoviePlayback(void) {
    MTHPStartPlayback(&Movie);
}

BOOL IsTHPMovieReadIdle(void) {
    BOOL enabled = OSDisableInterrupts();
    s32 pending = Movie.readPending;
    OSRestoreInterrupts(enabled);
    return pending == 0;
}

void StopTHPMovieReadsAndPlayback(void) {
    BOOL enabled = OSDisableInterrupts();
    Movie.streaming = 0;
    Movie.fillIdx = Movie.readIdx;
    Movie.playing = 0;
    OSRestoreInterrupts(enabled);
}

void StopTHPVideoAndFree(void) {
    if (Movie.header != NULL) {
        MovieFileOpen = FALSE;
        THPCloseFileAndWait(&Movie);
        if (Movie.header != NULL) {
            OSFree(Movie.header);
        }
        Movie.header = NULL;
        if (MovieBuffer != NULL) {
            OSFree(MovieBuffer);
        }
        MovieBuffer = NULL;
        memset(&Movie, 0, sizeof(MTHPPlayer));
    }
}

void THPMovieUpdate(void) {
    MTHPAdvanceFrameAndDecode(&Movie);
    THPMovieRequestStateMachineUnused();
}

BOOL IsTHPMovieReadyToStart(void) {
    if (Movie.playing == 1) {
        return FALSE;
    }
    return Movie.numReady > 0;
}

BOOL HasTHPMovieDecodedFrame(void) {
    return Movie.hasFrame;
}

void DrawTHPMovie(GXColor color) {
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (Movie.flags & MOVIE_DRAW_LOWER) {
        MTHPDrawCurrentFrame(&Movie, 0, 0x28, color);
    } else {
        MTHPDrawCurrentFrame(&Movie, 0, 0, color);
    }
}

BOOL IsTHPMovieInLast30Frames(void) {
    if (Movie.curFrame >= Movie.numFrames - 30) {
        return TRUE;
    }
    return FALSE;
}

s32 GetTHPMovieCurrentFrame(void) {
    return Movie.curFrame;
}

void THPCallback(s32 result, DVDFileInfo* fileInfo) {
    MTHPPlayer* p = (MTHPPlayer*)fileInfo->cb.userData;
    u32 next;
    if (result >= 0) {
        p->numReady++;
        if (p->readIdx != p->fillIdx) {
            if (!MovieFileOpen) {
                p->readPending = 0;
                p->numReady--;
            } else {
                p->file.cb.userData = p;
                DVDReadAsyncPrio(&p->file, p->frameBufs[p->fillIdx], p->header->frames[p->nextFrame].size,
                                 p->header->frames[p->nextFrame].offset, THPCallback, 2);
                p->bufFrame[p->fillIdx] = p->nextFrame;
                p->nextFrame++;
                if (p->nextFrame >= p->numFrames) {
                    if (p->loop) {
                        p->nextFrame = 0;
                    } else {
                        p->nextFrame = p->numFrames - 1;
                    }
                }
                next = p->fillIdx;
                next++;
                if (next >= p->numBuffers) {
                    next = 0;
                }
                p->fillIdx = next;
                p->readPending = 1;
            }
        } else {
            p->readPending = 0;
        }
    }
}

BOOL MTHPOpen(MTHPPlayer* p, char* path) {
    THPInit();
    p->texIdx = 0;
    p->numFrames = p->header->frameCount;
    p->width = p->header->width;
    p->height = p->header->height;
    p->streaming = 0;
    p->readPending = 0;
    return TRUE;
}

void THPCancelCallback(s32 result, DVDCommandBlock* block) {
    MovieCancelDone = 1;
}

void THPCloseFileAndWait(MTHPPlayer* p) {
    s32 status;
    MovieFileOpen = 0;
    p->hasFrame = 0;
    status = DVDGetCommandBlockStatus(&p->file.cb);
    MovieCancelDone = 0;
    if (status != 0) {
        if (!DVDCancelAsync(&p->file.cb, THPCancelCallback)) {
            MovieCancelDone = 1;
        }
    } else {
        MovieCancelDone = 1;
    }
    while (!MovieCancelDone) {
    }
    DVDClose(&p->file);
}

void MTHPSetStreaming(MTHPPlayer* p, s32 streaming) {
    p->streaming = streaming;
}

s32 MTHPCalcNeedMemory(MTHPPlayer* p) {
    s32 total = 0;
    u32 ySize;
    u32 bufSize;
    MvmFrame* frames;
    u32 i;
    PAD_STACK(8);

    p->maxFrameSize = 0;
    p->compression = 0.0f;
    frames = p->header->frames;
    for (i = 0; i < p->numFrames; i++) {
        u32 size = frames[i].size;
        if (size == 0) {
            return -1;
        }
        total += size;
        if (size > p->maxFrameSize) {
            p->maxFrameSize = size;
        }
    }
    p->compression = (f32)total / (f32)p->numFrames;
    p->compression = p->compression / ((f32)p->width * (f32)p->height / 8);
    if (p->streaming) {
        p->numBuffers = MOVIE_STREAM_BUFFERS;
        total = p->maxFrameSize * p->numBuffers;
    } else {
        p->numBuffers = p->numFrames;
    }
    ySize = p->width * p->height;
    p->desc.width = p->width;
    p->desc.height = p->height;
    total += ySize * 2;
    p->desc.sampling = 4;
    total += ySize / 4 * 2;
    p->desc.unk0 = 0;
    total += ySize / 4 * 2;
    total += THPCalcDecodeWorkSize(&p->desc, p->height);
    p->curFrame = 0;
    p->readIdx = 0;
    p->loop = 0;
    p->frameSize.width = p->width;
    p->frameSize.height = p->height;
    p->frameSize.unk4 = 0;
    bufSize = OSRoundUp32B(p->numBuffers * 4);
    total += bufSize;
    total += bufSize;
    total += OSRoundUp32B(p->numFrames * 4);
    return total;
}

void MTHPSetBuffer(MTHPPlayer* p, void* buf) {
    u8* cursor;
    u32 ySize;
    u32 uvSize;
    MvmFrame* frames;
    u32 i;
    u32 next;
    PAD_STACK(8);

    ySize = p->width * p->height;
    uvSize = p->width * p->height / 4;
    cursor = buf;
    p->frameBufs = buf;
    cursor += OSRoundUp32B(p->numBuffers * 4);
    p->bufFrame = (u32*)cursor;
    cursor += OSRoundUp32B(p->numBuffers * 4);
    frames = p->header->frames;
    if (p->streaming) {
        for (i = 0; i < p->numBuffers; i++) {
            p->frameBufs[i] = cursor;
            p->bufFrame[i] = -1;
            cursor += p->maxFrameSize;
        }
        p->nextFrame = 0;
        if (p->nextFrame >= p->numFrames) {
            p->nextFrame = 0;
        }
        p->fillIdx = 1;
        p->numReady = 0;
        if (!MovieFileOpen) {
            p->readPending = 0;
            p->numReady--;
        } else {
            p->file.cb.userData = p;
            DVDReadAsyncPrio(&p->file, p->frameBufs[p->fillIdx], p->header->frames[p->nextFrame].size,
                             p->header->frames[p->nextFrame].offset, THPCallback, 2);
            p->bufFrame[p->fillIdx] = p->nextFrame;
            p->nextFrame++;
            if (p->nextFrame >= p->numFrames) {
                if (p->loop) {
                    p->nextFrame = 0;
                } else {
                    p->nextFrame = p->numFrames - 1;
                }
            }
            next = p->fillIdx;
            next++;
            if (next >= p->numBuffers) {
                next = 0;
            }
            p->fillIdx = next;
            p->readPending = 1;
        }
    } else {
        for (i = 0; i < p->numFrames; i++) {
            u32 size = frames[i].size;
            p->frameBufs[i] = cursor;
            if (MovieFileOpen) {
                DVDReadPrio(&p->file, cursor, frames[i].size, frames[i].offset, 2);
            }
            cursor += size;
        }
    }
    for (i = 0; i < 2; i++) {
        p->tex[i].y = cursor;
        DCInvalidateRange(cursor, ySize);
        cursor += ySize;
        p->tex[i].u = cursor;
        DCInvalidateRange(cursor, uvSize);
        cursor += uvSize;
        p->tex[i].v = cursor;
        DCInvalidateRange(cursor, uvSize);
        cursor += uvSize;
    }
    p->decodeWork = (THPFileInfo*)cursor;
}

void MTHPDecodeCurrentFrame(MTHPPlayer* p) {
    BOOL enabled;
    s32 status;

    if (p->hasFrame != 1 || p->playing < 1) {
        return;
    }
    enabled = OSDisableInterrupts();
    p->decodeWork = THPVideoDecode(&p->frameSize, &status, p->decodeWork, p->frameBufs[p->readIdx], &p->desc);
    OSRestoreInterrupts(enabled);
    p->texIdx ^= 1;
    p->texIdx &= 1;
    if (p->width == 640) {
        THPDecompress640x480(p->decodeWork, p->tex[p->texIdx].y, p->tex[p->texIdx].u, p->tex[p->texIdx].v);
    } else {
        THPDecompress512x448(p->decodeWork, p->tex[p->texIdx].y, p->tex[p->texIdx].u, p->tex[p->texIdx].v);
    }
}

void MTHPSetLoop(MTHPPlayer* p, s32 loop) {
    p->loop = loop;
}

BOOL MTHPAdvanceFrameAndDecode(MTHPPlayer* p) {
    BOOL enabled;
    BOOL needDecode = FALSE;
    s32 ready;
    s32 i;
    PAD_STACK(8);

    enabled = OSDisableInterrupts();

    if (p->playing != 1) {
        if (!(p->flags & MOVIE_MANUAL_START) && p->numReady > 0) {
            MTHPStartPlayback(p);
        } else {
            return OSRestoreInterrupts(enabled);
        }
    }
    if (p->numReady > 0) {
#if VERSION == VERSION_PAL
        // TODO: PAL counts the frames from lastTime, at the movie's rate. Only the scheduling differs (so MTHPMain.c
        // links from its split there): the original loads the bus clock after `+ 2`, ours before it, a tie that
        // mwcc_whatif.py --against-version GWRP01 says comes from the order of generation. A `now` local, an fps
        // local, a clock local, `/ OS_TIMER_CLOCK` and the operand orders don't change it. Neither do the product in
        // `elapsed` or in a `ticks` local before OSTicksToSeconds, or `+ 2` inside the elapsed line (11 to 15-20).
        OSTime elapsed = OSGetTime() - p->lastTime;

        p->curFrame = OSTicksToSeconds((elapsed + 2) * p->header->fps);
#else
        OSTime now = OSGetTime();
        s32 frames = (OSTicksToMilliseconds(now - p->lastTime) + 2) * p->header->fps / 1000;
        p->lastTime = now;
        p->curFrame += frames;
#endif
        p->hasFrame = 1;
        if (p->curFrame >= p->numFrames) {
            if (!p->loop) {
                p->curFrame = p->numFrames - 1;
                MovieFinished = TRUE;
                OSRestoreInterrupts(enabled);
                return FALSE;
            }
            p->curFrame = 0;
            p->lastTime = OSGetTime();
        }
        ready = p->numReady;
        for (i = 0; i <= ready; i++) {
            u32 idx = p->readIdx + i;
            if (idx >= p->numBuffers) {
                idx -= p->numBuffers;
            }
            if (p->curFrame == p->bufFrame[idx]) {
                break;
            }
        }
        if (i > ready) {
            p->nextFrame = p->curFrame + 1;
            if (p->nextFrame >= p->numFrames) {
                if (p->loop) {
                    while (p->nextFrame >= p->numFrames) {
                        p->nextFrame -= p->numFrames;
                    }
                } else {
                    p->nextFrame = p->numFrames - 1;
                }
            }
            i--;
        }
        p->numReady -= i;
        p->readIdx += i;
        if (p->readIdx >= p->numBuffers) {
            p->readIdx -= p->numBuffers;
        }
        needDecode = TRUE;
    }
    OSRestoreInterrupts(enabled);
    MTHPReadNextFrameAsync(p);
    if (needDecode) {
        MTHPDecodeCurrentFrame(p);
    }
    return TRUE;
}

void MTHPStartPlayback(MTHPPlayer* p) {
    p->playing = 1;
    p->lastTime = OSGetTime();
}

void MTHPResetPlaybackState(MTHPPlayer* p) {
    p->playing = 0;
}

void MTHPReadNextFrameAsync(MTHPPlayer* p) {
    BOOL enabled = OSDisableInterrupts();
    u32 next;
    if (!p->streaming) {
        OSRestoreInterrupts(enabled);
        return;
    }
    if (p->readIdx != p->fillIdx && !p->readPending) {
        if (!MovieFileOpen) {
            p->readPending = 0;
            p->numReady--;
        } else {
            p->file.cb.userData = p;
            DVDReadAsyncPrio(&p->file, p->frameBufs[p->fillIdx], p->header->frames[p->nextFrame].size,
                             p->header->frames[p->nextFrame].offset, THPCallback, 2);
            p->bufFrame[p->fillIdx] = p->nextFrame;
            p->nextFrame++;
            if (p->nextFrame >= p->numFrames) {
                if (p->loop) {
                    p->nextFrame = 0;
                } else {
                    p->nextFrame = p->numFrames - 1;
                }
            }
            next = p->fillIdx;
            next++;
            if (next >= p->numBuffers) {
                next = 0;
            }
            p->fillIdx = next;
            p->readPending = 1;
        }
    }
    OSRestoreInterrupts(enabled);
}

void MTHPDrawCurrentFrame(MTHPPlayer* p, s16 x, s16 y, GXColor color) {
    MTHPTextureSet* tex;

    if (p->hasFrame != 1 || p->playing < 1) {
        return;
    }
    tex = &p->tex[p->texIdx];
    THPGXYuv2RgbSetup(color);
    THPGXYuv2RgbDraw(tex->y, tex->u, tex->v, x, y, p->width, p->height, p->width, p->height);
    THPGXRestore();
}
