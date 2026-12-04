#include <dolphin.h>
#include <string.h>
#include <stdlib.h>
#include "wr/jetski.h"
#include "placeholder.h"
#include <wr/wrAudioVisualizer.h>
#include <wr/wrSound.h>

// The visualizer of the sound test screen: draws the audio captured from the AI DMA into a C8 texture.
// TODO: see todo.md and the TODO of each function that doesn't match yet.

#define VIS_PALETTE_SIZE 256
#define VIS_FFT_SIZE 512
#define VIS_PALETTE_FADE_STEPS 32

// The texture is C8, in tiles of 8x4 texels
typedef struct StereoSample {
    s16 l;
    s16 r;
} StereoSample;

typedef struct VisualizerState {
    AIDCallback prevDMACallback;                 // 0x0
    s16 sampleBuffers[2][0x1180 / 2];            // 0x4, double-buffered PCM
    volatile s32 sampleBytesWritten;             // 0x2304
    s32 sampleBytesLastFrame;                    // 0x2308
    s32 sampleBufCapacity;                       // 0x230C
    s32 textureSize;                             // 0x2310
    u8 sampleBufWriteIdx;                        // 0x2314
    u8 mode;                                     // 0x2315, 0 blur, 1 zoom, 2 spectrum, 3 fire
    u8* texture;                                 // 0x2318
    u8* workBuffer;                              // 0x231C
    u16* tlutData;                               // 0x2320
    s32 paletteFadeStep;                         // 0x2324
    u16 paletteFrom[VIS_PALETTE_SIZE];           // 0x2328
    u16 paletteTo[VIS_PALETTE_SIZE];             // 0x2528
    s32 width;                                   // 0x2728
    s32 height;                                  // 0x272C
    s32 tilesX;                                  // 0x2730
    s32 tilesY;                                  // 0x2734
    GXTexObj texObj;                             // 0x2738
    GXTlutObj tlutObj;                           // 0x2758
    FFTStereoSample fftBuffer[VIS_FFT_SIZE];     // 0x2764, left and right
    s32 fftBitReverseTable[VIS_FFT_SIZE];        // 0x4764
    u8 spectrumPeaks[VIS_FFT_SIZE][3];           // 0x4F64, y, hold timer, fall speed
    u8 spectrumBars[VIS_FFT_SIZE][2];            // 0x5564, y, speed
} VisualizerState;

u8 SoundTestCheatProgress;
VisualizerState* AudioVisualizerState;
static f32 Pi = 3.14159f;

extern u8 SoundTestCheatEnabled;
extern u8 SoundTestCheatCharacter;
extern f32 SinTable[4096];
extern s32 ButtonDownBitfield[4];
extern JetSki JetSkis[];

#define VIS_ABS(x) ((x) >= 0 ? (x) : -(x))

// fabricated names. The offset is two statements, the tile and then the texel in it: as one expression MWCC adds the
// texture pointer in before the last term.
static u8 AudioVisualizerGetTexel(int x, int y) {
    int tileX = x >> 3;
    int tileY = y >> 2;
    int subX = x & 7;
    int subY = y & 3;
    int offset = (tileX + tileY * AudioVisualizerState->tilesX) << 5;
    offset += (subY << 3) + subX;
    return AudioVisualizerState->texture[offset];
}

static void AudioVisualizerSetTexel(int x, int y, int color) {
    if (y >= 0 && y < AudioVisualizerState->height) {
        int tileX = x >> 3;
        int tileY = y >> 2;
        int subX = x & 7;
        int subY = y & 3;
        int offset = (tileX + tileY * AudioVisualizerState->tilesX) << 5;
        offset += (subY << 3) + subX;
        AudioVisualizerState->texture[offset] = color;
    }
}

// fabricated names. The same with coordinates in 18.14 fixed point: written in the helper, (x >> 14) >> 3 is folded
// to x >> 17 as in the original, which an `x >> 14` argument to the helpers above isn't.
// An int result, returned through a named local, gives DrawTexturedSpan's frame: a u8 return type makes 1-byte result
// temps, and without the local the frame is 8 bytes short.
// TODO: DrawSpectrumBars is still 8 bytes short with AudioVisualizerSetTexelFx (its PAD_STACK); an unused local, a
// texture or tilesX local, a split offset, u8 or s32 parameters and a named SampleY result add none.
static int AudioVisualizerGetTexelFx(s32 x, s32 y) {
    int tileX = (x >> 14) >> 3;
    int tileY = (y >> 14) >> 2;
    int subX = (x >> 14) & 7;
    int subY = (y >> 14) & 3;
    int offset = (tileX + tileY * AudioVisualizerState->tilesX) << 5;
    int texel;
    offset += (subY << 3) + subX;
    texel = AudioVisualizerState->texture[offset];
    return texel;
}

static void AudioVisualizerSetTexelFx(s32 x, int y, int color) {
    if (y >= 0 && y < AudioVisualizerState->height) {
        int tileX = (x >> 14) >> 3;
        int tileY = y >> 2;
        int subX = (x >> 14) & 7;
        int subY = y & 3;
        int offset = (tileX + tileY * AudioVisualizerState->tilesX) << 5;
        offset += (subY << 3) + subX;
        AudioVisualizerState->texture[offset] = color;
    }
}

// fabricated: the same loop in AudioVisualizerInit and three cases of AudioVisualizerUpdate; as an inline it explains
// Init's frame and the scheduling of both.
static inline void AudioVisualizerCopyTextureToWork(void) {
    int x;
    int y;
    u8* row;

    for (y = 1; y < AudioVisualizerState->height - 2; y++) {
        row = AudioVisualizerState->workBuffer + y * AudioVisualizerState->width;
        for (x = 1; x < AudioVisualizerState->width - 1; x++) {
            row[x] = AudioVisualizerGetTexel(x, y);
        }
    }
}

void AudioSettingsDMACallback(void) {
    u32 addr = AIGetDMAStartAddr() + 0x80000000;
    u32 length = AIGetDMALength();
    DCInvalidateRange((void*)addr, length);
    if (AudioVisualizerState->sampleBytesWritten + length > AudioVisualizerState->sampleBufCapacity) {
        length = AudioVisualizerState->sampleBufCapacity - AudioVisualizerState->sampleBytesWritten;
    }
    if (length != 0) {
        memcpy(&AudioVisualizerState->sampleBuffers[AudioVisualizerState->sampleBufWriteIdx]
                   [AudioVisualizerState->sampleBytesWritten >> 1],
               (void*)addr, length);
    }
    AudioVisualizerState->sampleBytesWritten += length;
    AudioVisualizerState->prevDMACallback();
}

void FFTInitBitReverseTable(s32* table, s32 n) {
    int j;
    int i;
    s32 half = n / 2;

    table[0] = 0;
    for (i = 1; i < n; i *= 2, half >>= 1) {
        for (j = 0; j < i; j++) {
            table[j + i] = half + table[j];
        }
    }
    // Keep one entry of each pair to swap
    for (i = 0; i < n; i++) {
        if (i == table[i]) {
            table[i] = 0;
        } else {
            table[table[i]] = 0;
        }
    }
}

// fabricated; with the struct t here and the structs w and step in FFTStereo, its frame is the original's
static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {
    FFTComplex t;
    t.re = wRe * b->re - wIm * b->im;
    t.im = wRe * b->im + wIm * b->re;
    b->re = a->re - t.re;
    b->im = a->im - t.im;
    a->re += t.re;
    a->im += t.im;
}

// fabricated; written in FFTStereo with a `next` local, the copy of next into w.re stays an fmr
static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {
    f32 im = a->re * b->im + a->im * b->re;
    a->re = a->re * b->re - a->im * b->im;
    a->im = im;
}

// TODO: registers only: the float registers are one off, the original gives toSinIdx f1 and w.im f0 where ours
// gives toSinIdx f0 and every other value the register below the original's. mwcc_explain's annealing gets them by
// numbering w.re after step.re and w.im just after toSinIdx; the orders of the w and step initializations and
// declarations don't do it.
// The first swap's temp is also at 0x1C in the original, right above the second swap's (a later web, 0x14), where
// ours has the butterfly's wIm/wRe: so the original's first web is also made after parsing. temp declared in the
// if or after le, the swaps or the whole loop as an inline, the butterfly in place with temp, or w by pointer
// (which puts t at 0x1C but the frame 8 short) don't do it. Swap helpers inlined put their temps under FFTButterfly's
// objects (inlines are laid out newest first), block-local temps per swap and w or step declared at the top change
// nothing or worse, and the FFTComplexMul written in place with temp is worse (87 to 103).
void FFTStereo(FFTStereoSample* data, s32* table, s32 n) {
    FFTComplex temp;
    f32 toSinIdx = 4096.0f / (2.0f * Pi);
    int i;
    s32 le;

    for (i = 0; i < n; i++) {
        if (table[i]) {
            temp = data[i][0];
            data[i][0] = data[table[i]][0];
            data[table[i]][0] = temp;
            temp = data[i][1];
            data[i][1] = data[table[i]][1];
            data[table[i]][1] = temp;
        }
    }

    for (le = 1; le < n; le *= 2) {
        f32 angle = -Pi / le;
        FFTComplex step;
        FFTComplex w;
        int m;
        int j;
        int c;

        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];
        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];
        w.re = 1.0f;
        w.im = 0.0f;
        for (m = 0; m < le; m++) {
            for (j = m; j < n; j += le * 2) {
                for (c = 0; c < 2; c++) {
                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);
                }
            }
            FFTComplexMul(&w, &step);
        }
    }
}

#define RGB565(r, g, b) ((((r) & 0xF8) << 8) | (((g) & 0xFC) << 3) | (((b) & 0xF8) >> 3))

// fabricated; the end loops only unroll by 4 as in the original with this inline
static u16 PackRGB565(u8* color) {
    return RGB565(color[0], color[1], color[2]);
}

// fabricated
static u8 LerpColorChannel(u8 from, u8 to, s32 i, s32 n) {
    return from + i * (to - from) / n;
}

void AudioVisualizerPurpleWhitePalette(u16* palette, s32 n) {
    u8 colors[6][3] = {
        {0x00, 0x00, 0x00}, {0x8C, 0x00, 0xFA}, {0x8C, 0x8C, 0xFF},
        {0x8C, 0xFF, 0xFF}, {0xFF, 0xFF, 0xFF}, {0xFF, 0xFF, 0xFF},
    };
    s32 segLen = n / 5;
    int i;
    int j;

    memset(palette, 0, n * 2);
    for (i = 0; i < segLen; i++) {
        for (j = 0; j < 5; j++) {
            u8 r = LerpColorChannel(colors[j][0], colors[j + 1][0], i, segLen);
            u8 g = LerpColorChannel(colors[j][1], colors[j + 1][1], i, segLen);
            u8 b = LerpColorChannel(colors[j][2], colors[j + 1][2], i, segLen);
            palette[i + j * segLen] = RGB565(r, g, b);
        }
    }
    for (i = segLen * 5; i < n; i++) {
        palette[i] = PackRGB565(colors[5]);
    }
}

void AudioVisualizerRedYellowPalette(u16* palette, s32 n) {
    u8 colors[6][3] = {
        {0x00, 0x00, 0x00}, {0xFF, 0x00, 0x00}, {0xFF, 0xFF, 0x00},
        {0xFF, 0xFF, 0xFF}, {0xFF, 0xFF, 0xFF}, {0xFF, 0xFF, 0xFF},
    };
    s32 segLen = n / 5;
    int i;
    int j;

    memset(palette, 0, n * 2);
    for (i = 0; i < segLen; i++) {
        for (j = 0; j < 5; j++) {
            u8 r = LerpColorChannel(colors[j][0], colors[j + 1][0], i, segLen);
            u8 g = LerpColorChannel(colors[j][1], colors[j + 1][1], i, segLen);
            u8 b = LerpColorChannel(colors[j][2], colors[j + 1][2], i, segLen);
            palette[i + j * segLen] = RGB565(r, g, b);
        }
    }
    for (i = segLen * 5; i < n; i++) {
        palette[i] = PackRGB565(colors[5]);
    }
}

void AudioVisualizerRandomGradientPalette(u16* palette, s32 n) {
    u8 gradients[6][2][3] = {
        // TODO: green twice and no blue: probably a typo in the original
        {{0, 0, 0}, {0xFF, 0x00, 0x00}}, {{0, 0, 0}, {0x00, 0xFF, 0x00}}, {{0, 0, 0}, {0x00, 0xFF, 0x00}},
        {{0, 0, 0}, {0xFF, 0xFF, 0x00}}, {{0, 0, 0}, {0x00, 0xFF, 0xFF}}, {{0, 0, 0}, {0xFF, 0x00, 0xFF}},
    };
    u8 (*colors)[3] = gradients[rand() % 6];
    s32 segLen = n;
    int i;
    int j;

    memset(palette, 0, n * 2);
    for (i = 0; i < segLen; i++) {
        for (j = 0; j < 1; j++) {
            u8 r = LerpColorChannel(colors[j][0], colors[j + 1][0], i, segLen);
            u8 g = LerpColorChannel(colors[j][1], colors[j + 1][1], i, segLen);
            u8 b = LerpColorChannel(colors[j][2], colors[j + 1][2], i, segLen);
            palette[i + j * segLen] = RGB565(r, g, b);
        }
    }
    for (i = segLen * 1; i < n; i++) {
        palette[i] = PackRGB565(colors[1]);
    }
}

void AudioVisualizerPurpleCyanPalette(u16* palette, s32 n) {
    u8 colors[5][3] = {
        {0x00, 0x00, 0x00}, {0x50, 0x00, 0x80}, {0x8C, 0x00, 0xFA}, {0x00, 0x50, 0xFF}, {0x00, 0xFF, 0xFF},
    };
    s32 segLen = n / 4;
    int i;
    int j;

    memset(palette, 0, n * 2);
    for (i = 0; i < segLen; i++) {
        for (j = 0; j < 4; j++) {
            u8 r = LerpColorChannel(colors[j][0], colors[j + 1][0], i, segLen);
            u8 g = LerpColorChannel(colors[j][1], colors[j + 1][1], i, segLen);
            u8 b = LerpColorChannel(colors[j][2], colors[j + 1][2], i, segLen);
            palette[i + j * segLen] = RGB565(r, g, b);
        }
    }
    for (i = segLen * 4; i < n; i++) {
        palette[i] = PackRGB565(colors[4]);
    }
}

void AudioVisualizerLerpPalette(u16* from, u16* to, u16* out, s32 n, s32 step, s32 steps) {
    int i;
    int j;
    s32 b[3];
    s32 a[3];

    for (i = 0; i < n; i++) {
        a[0] = (*from >> 8) & 0xF8;
        a[1] = (*from >> 3) & 0xFC;
        a[2] = (*from++ << 3) & 0xF8;
        b[0] = (*to >> 8) & 0xF8;
        b[1] = (*to >> 3) & 0xFC;
        b[2] = (*to++ << 3) & 0xF8;
        for (j = 0; j < 3; j++) {
            a[j] += step * (b[j] - a[j]) / steps;
        }
        out[i] = RGB565(a[0], a[1], a[2]);
    }
    DCStoreRange(out, n * 2);
}

void AudioVisualizerUpdateFire(StereoSample* samples, s32 numSamples) {
    s32 width = AudioVisualizerState->width;
    s32 height = AudioVisualizerState->height;
    u8* work = AudioVisualizerState->workBuffer;
    u8* row = &work[width * (height - 1)];
    int x;
    int y;
    s32 v;
    u8* above;

    for (x = 0; x < width; x++) {
        s32 idx = x * numSamples / width;
        v = (VIS_ABS(samples[idx].l) + VIS_ABS(samples[idx].r)) / 48;
        if (v > 255) {
            v = 255;
        }
        row[x] = v;
    }
    for (y = 1; y < height - 1; y++) {
        row = &work[y * AudioVisualizerState->width];
        for (x = 1; x < width - 1; x++) {
            u8* p = &row[x];
            v = p[-1];
            v += p[1];
            p += AudioVisualizerState->width;
            v += p[-1];
            v += p[1];
            v += p[0];
            v /= 5;
            v--;
            if (v < 0) {
                v = 0;
            }
            AudioVisualizerSetTexel(x, y - 1, v);
            above = row - AudioVisualizerState->width;
            above[x] = v;
        }
    }
    DCStoreRange(AudioVisualizerState->texture, AudioVisualizerState->textureSize);
}

void AudioVisualizerInit(s32 width, s32 height) {
    BOOL enabled;

    AudioVisualizerState = OSAllocFromHeap(__OSCurrHeap, sizeof(VisualizerState));
    memset(AudioVisualizerState, 0, sizeof(VisualizerState));
    AudioVisualizerState->sampleBufCapacity = 0x1180;
    FFTInitBitReverseTable(AudioVisualizerState->fftBitReverseTable, VIS_FFT_SIZE);
    AudioVisualizerState->width = width;
    AudioVisualizerState->height = height;
    AudioVisualizerState->textureSize = AudioVisualizerState->width * AudioVisualizerState->height;
    AudioVisualizerState->tilesX = AudioVisualizerState->width >> 3;
    AudioVisualizerState->tilesY = AudioVisualizerState->height >> 2;
    AudioVisualizerState->texture = OSAllocFromHeap(__OSCurrHeap, AudioVisualizerState->textureSize);
    memset(AudioVisualizerState->texture, 0, AudioVisualizerState->textureSize);
    AudioVisualizerState->workBuffer = OSAllocFromHeap(__OSCurrHeap, AudioVisualizerState->textureSize);
    memset(AudioVisualizerState->workBuffer, 0, AudioVisualizerState->textureSize);
    AudioVisualizerState->tlutData = OSAllocFromHeap(__OSCurrHeap, VIS_PALETTE_SIZE * sizeof(u16));
    memset(AudioVisualizerState->tlutData, 0, VIS_PALETTE_SIZE * sizeof(u16));
    GXInitTlutObj(&AudioVisualizerState->tlutObj, AudioVisualizerState->tlutData, GX_TL_RGB565, VIS_PALETTE_SIZE);
    AudioVisualizerRedYellowPalette(AudioVisualizerState->paletteTo, VIS_PALETTE_SIZE);
    memcpy(AudioVisualizerState->paletteFrom, AudioVisualizerState->tlutData, VIS_PALETTE_SIZE * sizeof(u16));
    AudioVisualizerState->paletteFadeStep = 0;
    AudioVisualizerCopyTextureToWork();
    GXInitTexObjCI(&AudioVisualizerState->texObj, AudioVisualizerState->texture, AudioVisualizerState->width,
                   AudioVisualizerState->height, GX_TF_C8, GX_CLAMP, GX_CLAMP, GX_FALSE, GX_TLUT0);
    GXInitTexObjLOD(&AudioVisualizerState->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    enabled = OSDisableInterrupts();
    AudioVisualizerState->prevDMACallback = AIRegisterDMACallback(AudioSettingsDMACallback);
    OSRestoreInterrupts(enabled);
}

static const u16 SoundTestCheatButtonSequence[11] = {
    PAD_BUTTON_UP,   PAD_BUTTON_UP,    PAD_BUTTON_DOWN, PAD_BUTTON_DOWN, PAD_BUTTON_LEFT, PAD_BUTTON_RIGHT,
    PAD_BUTTON_LEFT, PAD_BUTTON_RIGHT, PAD_BUTTON_A,    PAD_BUTTON_X,    PAD_TRIGGER_Z,
};

void AudioVisualizerUpdate(void) {
    BOOL enabled;

    if (AudioVisualizerState == NULL) {
        return;
    }
    if (ButtonDownBitfield[0] & PAD_TRIGGER_Z) {
        AudioVisualizerState->mode++;
        if (AudioVisualizerState->mode >= 4) {
            AudioVisualizerState->mode = 0;
        }
        switch (AudioVisualizerState->mode) {
        case 2:
            memset(AudioVisualizerState->spectrumPeaks, 0xFF, sizeof(AudioVisualizerState->spectrumPeaks));
            memset(AudioVisualizerState->spectrumBars, 0xFF, sizeof(AudioVisualizerState->spectrumBars));
            AudioVisualizerPurpleCyanPalette(AudioVisualizerState->paletteTo, VIS_PALETTE_SIZE);
            memcpy(AudioVisualizerState->paletteFrom, AudioVisualizerState->tlutData, VIS_PALETTE_SIZE * sizeof(u16));
            AudioVisualizerState->paletteFadeStep = 0;
            memcpy(AudioVisualizerState->workBuffer, AudioVisualizerState->texture, AudioVisualizerState->textureSize);
            break;
        case 3:
            AudioVisualizerPurpleWhitePalette(AudioVisualizerState->paletteTo, VIS_PALETTE_SIZE);
            memcpy(AudioVisualizerState->paletteFrom, AudioVisualizerState->tlutData, VIS_PALETTE_SIZE * sizeof(u16));
            AudioVisualizerState->paletteFadeStep = 0;
            memset(AudioVisualizerState->workBuffer, 0, AudioVisualizerState->textureSize);
            AudioVisualizerCopyTextureToWork();
            break;
        case 1:
            AudioVisualizerRandomGradientPalette(AudioVisualizerState->paletteTo, VIS_PALETTE_SIZE);
            memcpy(AudioVisualizerState->paletteFrom, AudioVisualizerState->tlutData, VIS_PALETTE_SIZE * sizeof(u16));
            AudioVisualizerState->paletteFadeStep = 0;
            AudioVisualizerCopyTextureToWork();
            break;
        default:
        case 0:
            AudioVisualizerRedYellowPalette(AudioVisualizerState->paletteTo, VIS_PALETTE_SIZE);
            memcpy(AudioVisualizerState->paletteFrom, AudioVisualizerState->tlutData, VIS_PALETTE_SIZE * sizeof(u16));
            AudioVisualizerState->paletteFadeStep = 0;
            AudioVisualizerCopyTextureToWork();
            break;
        }
    }
    if (ButtonDownBitfield[0] != 0) {
        if (ButtonDownBitfield[0] == SoundTestCheatButtonSequence[SoundTestCheatProgress]
            && (SoundTestCheatProgress != 10 || AudioVisualizerState->mode == 0)) {
            SoundTestCheatProgress++;
            if (SoundTestCheatProgress == 11) {
                SoundTestCheatEnabled = 1;
                SoundTestCheatCharacter = JetSkis[0].character;
                if (SoundTestCheatCharacter >= 8) {
                    SoundTestCheatCharacter = 0;
                }
                PlaySfx(0xCC, 0x7F, 0x40);
            }
        } else {
            SoundTestCheatProgress = 0;
        }
    }
    enabled = OSDisableInterrupts();
    AudioVisualizerState->sampleBytesLastFrame = AudioVisualizerState->sampleBytesWritten;
    AudioVisualizerState->sampleBytesWritten = 0;
    AudioVisualizerState->sampleBufWriteIdx ^= 1;
    OSRestoreInterrupts(enabled);
}

// TODO: registers only (79 wrong lines, 13 with registers masked, all scheduling that follows the registers).
// In the original the loop count stays live through its loop: no instruction in the dy loop uses r5 (dy) and none in
// the dx loop uses r0 (dx), yet the texel temps there take r30/r28 instead. mwcc_explain --replay with dy linked to
// the dy loop's values and dx to the dx loop's, and dx, dy, stepX, stepY, c numbered in that order (declared first to
// last), gives all but 7 of the 41 wrong registers; neither edit alone does. No source found that keeps the count
// live: i counting down, `<`, unsigned or short i, dy/dx as the counter (breaks the hoisting of (dx - dy) * 2),
// while forms, and `int i = 0` shared by both loops (79/9, i's increment is still removed) don't. Earlier: no
// declaration order, reusing x1/y1 for dx/dy, dy initialized at its declaration, i per branch, rewrite_search, the
// permuter (only deletes statements).
void AudioVisualizerDrawLine(s32 x0, s32 y0, s32 x1, s32 y1, s32 color, s32 colorStep) {
    s32 stepY = 1;
    s32 c = color << 14;
    s32 stepX = 1;
    s32 dy;
    int i;
    s32 dx = x1 - x0;
    s32 err;
    s32 inc;

    if (dx < 0) {
        dx = -dx;
        stepX = -1;
    }
    dy = y1 - y0;
    if (dy < 0) {
        dy = -dy;
        stepY = -1;
    }
    AudioVisualizerSetTexel(x0, y0, c >> 14);
    if (dy > dx) {
        inc = dx * 2;
        err = inc - dy;
        for (i = 0; i != dy; i++) {
            c += colorStep;
            y0 += stepY;
            if (err > 0) {
                x0 += stepX;
                err += (dx - dy) * 2;
            } else {
                err += inc;
            }
            AudioVisualizerSetTexel(x0, y0, c >> 14);
        }
    } else {
        inc = dy * 2;
        err = inc - dx;
        for (i = 0; i != dx; i++) {
            c += colorStep;
            x0 += stepX;
            if (err > 0) {
                y0 += stepY;
                err += (dy - dx) * 2;
            } else {
                err += inc;
            }
            // TODO: << where the other branch has >>, probably a bug in the original
            AudioVisualizerSetTexel(x0, y0, c << 14);
        }
    }
}

// fabricated name. The y coordinate of a stereo sample, written like this for the two separate divisions in the asm;
// as an inline it explains the frame of AudioVisualizerDrawWaveform.
static s32 AudioVisualizerSampleY(StereoSample* sample) {
    return AudioVisualizerState->height / 2 + AudioVisualizerState->height * ((sample->l + sample->r) >> 9) / 2 / 64;
}

void AudioVisualizerDrawWaveform(StereoSample* samples, s32 numSamples) {
    s32 endX = AudioVisualizerState->width << 14;
    s32 size = AudioVisualizerState->textureSize;
    s32 x;
    s32 stepX = endX / numSamples;
    s32 prevX = 0;
    s32 prevY = AudioVisualizerSampleY(&samples[0]);
    s32 s;
    s32 stepS = 0x4000;
    s32 endS = numSamples << 14;

    if (stepX < 0x4000) {
        stepS = endS / AudioVisualizerState->width;
        stepX = 0x4000;
    }
    for (x = stepX, s = stepS; s < endS && x < endX; x += stepX, s += stepS) {
        s32 y = AudioVisualizerSampleY(&samples[s >> 14]);
        AudioVisualizerDrawLine(prevX >> 14, prevY, x >> 14, y, 0xFF, 0);
        prevX = x;
        prevY = y;
    }
    DCStoreRange(AudioVisualizerState->texture, size);
}

void AudioVisualizerDrawSpectrumBars(StereoSample* samples, u8 (*peaks)[3], u8 (*bars)[2], s32 numSamples) {
    s32 endX = AudioVisualizerState->width << 14;
    s32 top;
    s32 size = AudioVisualizerState->textureSize;
    s32 x;
    s32 stepX = endX / numSamples;
    s32 s;
    s32 stepS = 0x4000;
    s32 colorStep = 0x200000 / AudioVisualizerState->height;
    s32 endS = numSamples << 14;
    PAD_STACK(8);

    if (stepX < 0x4000) {
        stepS = endS / AudioVisualizerState->width;
        stepX = 0x4000;
    }
    stepS *= 2;
    stepX *= 2;
    for (x = 0, s = stepS; s < endS && x < endX; x += stepX, s += stepS) {
        s32 idx = s >> 14;
        s32 y = AudioVisualizerSampleY(&samples[idx]);
        s32 fall;

        if (y < 1) {
            y = 1;
        }
        if (y < bars[idx][0]) {
            bars[idx][0] = y;
            bars[idx][1] = 1;
        }
        if (y < peaks[idx][0]) {
            peaks[idx][0] = y;
            peaks[idx][1] = 3;
            peaks[idx][2] = 0;
        } else if (peaks[idx][1] != 0) {
            peaks[idx][1]--;
        } else {
            fall = peaks[idx][2] >> 2;
            if (peaks[idx][0] < AudioVisualizerState->height - 1 - fall) {
                peaks[idx][0] += fall;
            } else {
                peaks[idx][0] = AudioVisualizerState->height - 1;
            }
            if (peaks[idx][2] < 0xFF) {
                peaks[idx][2]++;
            }
        }
        top = bars[idx][0];
        AudioVisualizerDrawLine(x >> 14, AudioVisualizerState->height - 1, x >> 14, top, 0x80, colorStep);
        AudioVisualizerSetTexelFx(x, peaks[idx][0], 0xFF);
        top += bars[idx][1];
        if (top >= AudioVisualizerState->height) {
            top = AudioVisualizerState->height - 1;
        }
        bars[idx][0] = top;
        if (bars[idx][1] < 0xFA) {
            bars[idx][0] += top;
        }
    }
    DCStoreRange(AudioVisualizerState->texture, size);
}

// TODO: one copy left: the original adds x straight into the loop's pointer (r3), ours adds it into `out` and copies
// it (mwcc_whatif: the copy stays because the two loops of the unrolling don't both see it). Indexing out[i] makes
// the pointer a late strength-reduction temp, which gives the loop's registers (69 to 3 lines); adding y * stride and
// x apart gives the original's (out + y * stride) + x (2). Every named pointer, out[x + i], an inline with dst[i],
// and loops from i = x keep the copy or lose the registers.
void AudioVisualizerDrawTexturedSpan(s32 x, s32 y, s32 len, s32 u, s32 v, s32 stepU, s32 stepV, u8* out, s32 stride) {
    int i;

    if (y < 0 || y >= AudioVisualizerState->height) {
        return;
    }
    if (x < 0) {
        s32 skip = -x;
        len -= skip;
        u += stepU * skip;
        v += stepV * skip;
        x = 0;
    }
    if (x + len > AudioVisualizerState->width) {
        len -= x + len - AudioVisualizerState->width;
    }
    if (len > 0) {
        out += y * stride;
        out += x;
        for (i = 0; i < len; i++) {
            out[i] = AudioVisualizerGetTexelFx(u, v);
            u += stepU;
            v += stepV;
        }
    }
}

// TODO: registers only: the loads of quad[left][0], uvs[left][0] and uvs[right][0] in the setup rotate r17-r19.
// The compiler spills (two colouring rounds); mwcc_explain's search of the last round finds no declaration order, and
// its annealing wants the loads of quad[left][0] and quad[right][0] with one neighbour fewer each: in ours the first
// is live across first - 1 and the second across leftDX. Tried: all 720 orders of the six setup differences, left
// and right or the heights in other orders, leftX/leftU/leftV set first and subtracted, the rewrites of rewrite_search,
// right before left, (first + 3) & 3, *quad[left]. mwcc_sched: every block is in the original's order, so it is the
// numbering of the three loads that picks their spill-candidate order, not the schedule.
void AudioVisualizerDrawTexturedQuad(s32 (*quad)[2], s32 (*uvs)[2], u8* out, s32 stride) {
    s32 minY = quad[0][1];
    s32 first = 0;
    int i;
    s32 edges;
    s32 left;
    s32 right;
    int leftHeight;
    int rightHeight;
    s32 leftU, leftV, stepLeftU, stepLeftV;
    s32 rightU, rightV, stepRightU, stepRightV;
    s32 leftX, stepLeftX, rightX, stepRightX;
    s32 y;
    s32 dx, du, dv;
    s32 prev;

    for (i = 0; i < 4; i++) {
        if (quad[i][1] < minY) {
            first = i;
            minY = quad[i][1];
        }
    }
    left = (first + 1) & 3;
    right = (first - 1) & 3;
    leftHeight = (quad[left][1] - quad[first][1]) >> 14;
    rightHeight = (quad[right][1] - quad[first][1]) >> 14;
    {
        s32 leftDX = quad[left][0] - quad[first][0];
        s32 rightDX = quad[right][0] - quad[first][0];
        s32 leftDU = uvs[left][0] - uvs[first][0];
        s32 leftDV = uvs[left][1] - uvs[first][1];
        s32 rightDU = uvs[right][0] - uvs[first][0];
        s32 rightDV = uvs[right][1] - uvs[first][1];
        if (leftHeight != 0) {
            stepLeftU = leftDU / leftHeight;
            stepLeftV = leftDV / leftHeight;
            stepLeftX = (leftDX << 14) / leftHeight;
        } else {
            stepLeftX = stepLeftU = stepLeftV = 0;
        }
        if (rightHeight != 0) {
            stepRightU = rightDU / rightHeight;
            stepRightV = rightDV / rightHeight;
            stepRightX = rightDX / rightHeight;
        } else {
            // TODO: stepRightX stays uninitialized here, probably a bug in the original
            stepRightU = stepRightV = 0;
        }
    }
    leftU = rightU = uvs[first][0];
    leftV = rightV = uvs[first][1];
    leftX = rightX = quad[first][0];
    y = quad[first][1] >> 14;
    edges = 4;
    while (edges > 0) {
        while (leftHeight > 0 && rightHeight > 0) {
            s32 width = (rightX - leftX) >> 14;
            s32 spanX = leftX >> 14;
            s32 spanU = leftU;
            s32 spanV = leftV;
            s32 spanDU = rightU - leftU;
            s32 spanDV = rightV - leftV;
            if (width > 0) {
                AudioVisualizerDrawTexturedSpan(spanX, y, width, spanU, spanV, spanDU / width, spanDV / width, out, stride);
            }
            leftU += stepLeftU;
            rightU += stepRightU;
            leftV += stepLeftV;
            rightV += stepRightV;
            leftX += stepLeftX;
            rightX += stepRightX;
            y++;
            leftHeight--;
            rightHeight--;
        }
        if (leftHeight <= 0) {
            prev = left;
            left = (left + 1) & 3;
            leftHeight = (quad[left][1] - quad[prev][1]) >> 14;
            dx = quad[left][0] - quad[prev][0];
            du = uvs[left][0] - uvs[prev][0];
            dv = uvs[left][1] - uvs[prev][1];
            edges--;
            if (leftHeight != 0) {
                stepLeftU = du / leftHeight;
                stepLeftV = dv / leftHeight;
                stepLeftX = dx / leftHeight;
            } else {
                stepLeftX = stepLeftU = stepLeftV = 0;
            }
            leftX = quad[prev][0];
            leftU = uvs[prev][0];
            leftV = uvs[prev][1];
        }
        if (rightHeight <= 0) {
            prev = right;
            right = (right - 1) & 3;
            rightHeight = (quad[right][1] - quad[prev][1]) >> 14;
            dx = quad[right][0] - quad[prev][0];
            du = uvs[right][0] - uvs[prev][0];
            dv = uvs[right][1] - uvs[prev][1];
            edges--;
            if (rightHeight != 0) {
                stepRightU = du / rightHeight;
                stepRightV = dv / rightHeight;
                stepRightX = dx / rightHeight;
            } else {
                stepRightX = stepRightU = stepRightV = 0;
            }
            rightX = quad[prev][0];
            rightU = uvs[prev][0];
            rightV = uvs[prev][1];
        }
    }
}

void AudioVisualizerUpdateSpectrum(StereoSample* samples, u8 (*peaks)[3], u8 (*bars)[2], s32 numSamples) {
    s32 width = AudioVisualizerState->width;
    int x;
    int y;
    s32 sum;

    for (y = 1; y < AudioVisualizerState->height - 1; y++) {
        u8* row = AudioVisualizerState->workBuffer + y * width;
        for (x = 1; x < width - 1; x++) {
            row[x] = AudioVisualizerGetTexel(x, y);
        }
    }
    for (y = 1; y < AudioVisualizerState->height - 1; y++) {
        u8* row = &AudioVisualizerState->workBuffer[y * width];
        for (x = 1; x < width - 1; x++) {
            sum = row[x];
            sum += row[x - width];
            sum += row[x - width - 1];
            sum += row[x - width + 1];
            sum += row[x - 1];
            sum += row[x + 1];
            sum += row[x + width];
            sum += row[x + width - 1];
            sum += row[x + width + 1];
            sum /= 10;
            AudioVisualizerSetTexel(x, y, sum);
        }
    }
    AudioVisualizerDrawSpectrumBars(samples, peaks, bars, numSamples);
}

void AudioVisualizerUpdateBlurWaveform(StereoSample* samples, s32 numSamples) {
    s32 width = AudioVisualizerState->width;
    int x;
    int y;
    s32 sum;

    for (y = 1; y < AudioVisualizerState->height - 1; y++) {
        u8* row = AudioVisualizerState->workBuffer + y * width;
        for (x = 1; x < width - 1; x++) {
            row[x] = AudioVisualizerGetTexel(x, y);
        }
    }
    for (y = 1; y < AudioVisualizerState->height - 1; y++) {
        u8* row = &AudioVisualizerState->workBuffer[y * width];
        for (x = 1; x < width - 1; x++) {
            sum = row[x];
            sum += row[x - width];
            sum += row[x - width - 1];
            sum += row[x - width + 1];
            sum += row[x - 1];
            sum += row[x + 1];
            sum += row[x + width];
            sum += row[x + width - 1];
            sum += row[x + width + 1];
            sum /= 11;
            AudioVisualizerSetTexel(x, y, sum);
        }
    }
    AudioVisualizerDrawWaveform(samples, numSamples);
}

// quad and uvs are flat arrays: only that unrolls like the original.
void AudioVisualizerUpdateZoomWaveform(StereoSample* samples, s32 numSamples) {
    s32 quad[8] = {-1, -1, -1, 1, 1, 1, 1, -1};
    s32 uvs[8] = {0, 0, 0, 1, 1, 1, 1, 0};
    s32 endX;
    s32 endY;
    s32 width;
    int x;
    int y;
    int i;
    s32 sum;
    PAD_STACK(8);

    width = AudioVisualizerState->width;
    endX = width << 14;
    endY = AudioVisualizerState->height << 14;

    for (i = 0; i < 8; i += 2) {
        quad[i] = (endX / 2) * quad[i] * 66 / 64;
        quad[i + 1] = (endY / 2) * quad[i + 1] * 66 / 64;
        quad[i] += (endX / 2);
        quad[i + 1] += (endY / 2);
        uvs[i] *= endX;
        uvs[i + 1] *= endY;
    }
    memset(AudioVisualizerState->workBuffer, 0, AudioVisualizerState->textureSize);
    AudioVisualizerDrawTexturedQuad((s32(*)[2])quad, (s32(*)[2])uvs, AudioVisualizerState->workBuffer, width);
    for (y = 1; y < AudioVisualizerState->height - 1; y++) {
        u8* row = &AudioVisualizerState->workBuffer[y * width];
        for (x = 1; x < width - 1; x++) {
            sum = row[x];
            sum += row[x - width];
            sum += row[x - width - 1];
            sum += row[x - width + 1];
            sum += row[x - 1];
            sum += row[x + 1];
            sum += row[x + width];
            sum += row[x + width - 1];
            sum += row[x + width + 1];
            sum /= 10;
            AudioVisualizerSetTexel(x, y, sum);
        }
    }
    AudioVisualizerDrawWaveform(samples, numSamples);
}

// fabricated; .sdata2 has its constants before the white of AudioVisualizerDraw, so it is defined before that function
static void AudioVisualizerFFTToSamples(StereoSample* samples) {
    FFTStereoSample* fft = AudioVisualizerState->fftBuffer;
    int i;

    for (i = 0; i < VIS_FFT_SIZE; i++) {
        f32 l = fft[i][0].re - fft[i][0].im;
        f32 r = fft[i][1].re - fft[i][1].im;
        samples[i].l = 16384.0f + l / 2;
        samples[i].r = 16384.0f + r / 2;
    }
}

void AudioVisualizerDraw(GXTexObj* mask, s32 x0, s32 y0, s32 x1, s32 y1, GXColor color, f32 u0, f32 v0, f32 u1,
                         f32 v1) {
    s16 pos[4][2] = {{0, 0}, {1, 0}, {1, 1}, {0, 1}};
    f32 uv[4][2] = {{0.0f, 0.0f}, {1.0f, 0.0f}, {1.0f, 1.0f}, {0.0f, 1.0f}};
    f32 maskUv[4][2] = {{0.0f, 0.0f}, {1.0f, 0.0f}, {1.0f, 1.0f}, {0.0f, 1.0f}};
    GXColor white = {0xFF, 0xFF, 0xFF, 0xFF};
    FFTStereoSample* fft;
    s32* table;
    s32 numBytes;
    StereoSample* samples;
    int i;
    s32 w;
    s32 h;
    PAD_STACK(8);

    if (AudioVisualizerState == NULL) {
        return;
    }
    numBytes = AudioVisualizerState->sampleBytesLastFrame;
    samples = (StereoSample*)AudioVisualizerState->sampleBuffers[AudioVisualizerState->sampleBufWriteIdx ^ 1];
    fft = AudioVisualizerState->fftBuffer;
    table = AudioVisualizerState->fftBitReverseTable;
    for (i = 0; i < VIS_FFT_SIZE; i++) {
        fft[i][1].im = 0.0f;
        fft[i][0].im = 0.0f;
        fft[i][0].re = samples[i].l;
        fft[i][1].re = samples[i].r;
    }
    FFTStereo(fft, table, VIS_FFT_SIZE);
    if (AudioVisualizerState->paletteFadeStep <= VIS_PALETTE_FADE_STEPS) {
        AudioVisualizerLerpPalette(AudioVisualizerState->paletteFrom, AudioVisualizerState->paletteTo,
                                   AudioVisualizerState->tlutData, VIS_PALETTE_SIZE,
                                   AudioVisualizerState->paletteFadeStep, VIS_PALETTE_FADE_STEPS);
        AudioVisualizerState->paletteFadeStep++;
        if (AudioVisualizerState->paletteFadeStep == VIS_PALETTE_FADE_STEPS + 1 && AudioVisualizerState->mode == 1) {
            AudioVisualizerState->paletteFadeStep = 0;
            AudioVisualizerRandomGradientPalette(AudioVisualizerState->paletteTo, VIS_PALETTE_SIZE);
            memcpy(AudioVisualizerState->paletteFrom, AudioVisualizerState->tlutData, VIS_PALETTE_SIZE * sizeof(u16));
        }
    }
    switch (AudioVisualizerState->mode) {
    case 2:
        AudioVisualizerFFTToSamples(samples);
        AudioVisualizerUpdateSpectrum(samples, AudioVisualizerState->spectrumPeaks, AudioVisualizerState->spectrumBars, 0x100);
        break;
    case 3:
        AudioVisualizerUpdateFire(samples, numBytes / 4);
        break;
    case 1:
        AudioVisualizerUpdateZoomWaveform(samples, numBytes / 4);
        break;
    default:
    case 0:
        AudioVisualizerUpdateBlurWaveform(samples, numBytes / 4);
        break;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, white);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXLoadTlut(&AudioVisualizerState->tlutObj, GX_TLUT0);
    GXLoadTexObj(&AudioVisualizerState->texObj, GX_TEXMAP0);
    w = x1 - x0;
    h = y1 - y0;
    for (i = 0; i < 4; i++) {
        pos[i][0] = x0 + w * pos[i][0];
        pos[i][1] = y0 + h * pos[i][1];
    }
    if (mask == NULL) {
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        GXSetNumTexGens(1);
        GXSetNumTevStages(1);
        GXSetTevColor(GX_TEVREG1, color);
        GXSetTevKAlphaSel(GX_TEVSTAGE0, GX_TEV_KASEL_1);
        GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_TEXC, GX_CC_C1, GX_CC_ZERO);
        GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ONE, GX_CA_A1, GX_CA_ZERO);
        GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        for (i = 0; i < 4; i++) {
            GXPosition2s16(pos[i][0], pos[i][1]);
            GXTexCoord2f32(uv[i][0], uv[i][1]);
        }
        GXEnd();
    } else {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
        GXSetNumTexGens(2);
        GXSetNumTevStages(2);
        GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_TEXA, GX_CA_ZERO);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXLoadTexObj(mask, GX_TEXMAP1);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 14);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 14);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
        maskUv[0][0] = maskUv[3][0] = u0;
        maskUv[0][1] = maskUv[1][1] = v0;
        maskUv[1][0] = maskUv[2][0] = u1;
        maskUv[2][1] = maskUv[3][1] = v1;
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        for (i = 0; i < 4; i++) {
            GXPosition2s16(pos[i][0], pos[i][1]);
            GXTexCoord2f32(uv[i][0], uv[i][1]);
            GXTexCoord2f32(maskUv[i][0], maskUv[i][1]);
        }
        GXEnd();
    }
}

void AudioVisualizerFree(void) {
    BOOL enabled;
    PAD_STACK(8);

    enabled = OSDisableInterrupts();
    AIRegisterDMACallback(AudioVisualizerState->prevDMACallback);
    OSRestoreInterrupts(enabled);
    if (AudioVisualizerState != NULL) {
        if (AudioVisualizerState->texture != NULL) {
            OSFreeToHeap(__OSCurrHeap, AudioVisualizerState->texture);
        }
        if (AudioVisualizerState->workBuffer != NULL) {
            OSFreeToHeap(__OSCurrHeap, AudioVisualizerState->workBuffer);
        }
        if (AudioVisualizerState->tlutData != NULL) {
            OSFreeToHeap(__OSCurrHeap, AudioVisualizerState->tlutData);
        }
        OSFreeToHeap(__OSCurrHeap, AudioVisualizerState);
    }
    AudioVisualizerState = NULL;
}

void AudioSettingsComputeSpeakerLevels(s32 mode, u8* levels) {
    s32 sums[4];
    StereoSample* samples;
    s32 n;
    int i;
    int j;

    for (i = 0; i < 4; i++) {
        levels[i] = 0;
        sums[i] = 0;
    }
    if (AudioVisualizerState == NULL) {
        return;
    }
    n = (u32)AudioVisualizerState->sampleBytesLastFrame / 4;
    samples = (StereoSample*)AudioVisualizerState->sampleBuffers[AudioVisualizerState->sampleBufWriteIdx ^ 1];
    switch (mode) {
    case 0:
        for (i = 0, j = 0; i < n; i += 2, j++) {
            s32 level = VIS_ABS((samples[j].l + samples[j].r) / 2);
            sums[2] += level;
        }
        levels[2] = sums[2] / n;
        break;
    case 1:
        for (i = 0, j = 0; i < n; i += 2, j++) {
            s32 level = VIS_ABS(samples[j].l);
            sums[1] += level;
            level = VIS_ABS(samples[j].r);
            sums[0] += level;
        }
        levels[1] = sums[1] / n;
        levels[0] = sums[0] / n;
        break;
    case 2:
        for (i = 0, j = 0; i < n; i += 2, j++) {
            s16 l = samples[j].l;
            s16 r = samples[j].r;
            s16 absL = VIS_ABS(l);
            s16 absR = VIS_ABS(r);
            s16 center = (l + r) - VIS_ABS(absL - absR);
            s16 rightOnly;
            s16 leftOnly;
            s16 level;
            level = VIS_ABS(center);
            sums[2] += level >> 1;
            sums[3] += (s16)(absL + absR - VIS_ABS(l + r)) >> 1;
            rightOnly = absR - absL;
            level = rightOnly < 0 ? 0 : rightOnly;
            sums[0] += level;
            leftOnly = absL - absR;
            level = leftOnly < 0 ? 0 : leftOnly;
            sums[1] += level;
        }
        levels[0] = sums[0] / n;
        levels[1] = sums[1] / n;
        levels[2] = sums[2] / n;
        levels[3] = sums[3] / n;
        break;
    }
}
