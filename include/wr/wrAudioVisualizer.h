#ifndef WR_WRAUDIOVISUALIZER_H
#define WR_WRAUDIOVISUALIZER_H

// Functions of wrAudioVisualizer.c.

#include <dolphin.h>

typedef struct FFTComplex {
    f32 re;
    f32 im;
} FFTComplex;

// The left and the right channel
typedef FFTComplex FFTStereoSample[2];

typedef struct StereoSample StereoSample;

void AudioSettingsDMACallback(void);
void FFTInitBitReverseTable(s32* table, s32 n);
void FFTStereo(FFTStereoSample* data, s32* table, s32 n);
void AudioVisualizerPurpleWhitePalette(u16* palette, s32 n);
void AudioVisualizerRedYellowPalette(u16* palette, s32 n);
void AudioVisualizerRandomGradientPalette(u16* palette, s32 n);
void AudioVisualizerPurpleCyanPalette(u16* palette, s32 n);
void AudioVisualizerLerpPalette(u16* from, u16* to, u16* out, s32 n, s32 step, s32 steps);
void AudioVisualizerUpdateFire(StereoSample* samples, s32 numSamples);
void AudioVisualizerInit(s32 width, s32 height);
void AudioVisualizerUpdate(void);
void AudioVisualizerDrawLine(s32 x0, s32 y0, s32 x1, s32 y1, s32 color, s32 colorStep);
void AudioVisualizerDrawWaveform(StereoSample* samples, s32 numSamples);
void AudioVisualizerDrawSpectrumBars(StereoSample* samples, u8 (*peaks)[3], u8 (*bars)[2], s32 numSamples);
void AudioVisualizerDrawTexturedSpan(s32 x, s32 y, s32 len, s32 u, s32 v, s32 stepU, s32 stepV, u8* out, s32 stride);
void AudioVisualizerDrawTexturedQuad(s32 (*quad)[2], s32 (*uvs)[2], u8* out, s32 stride);
void AudioVisualizerUpdateSpectrum(StereoSample* samples, u8 (*peaks)[3], u8 (*bars)[2], s32 numSamples);
void AudioVisualizerUpdateBlurWaveform(StereoSample* samples, s32 numSamples);
void AudioVisualizerUpdateZoomWaveform(StereoSample* samples, s32 numSamples);
void AudioVisualizerDraw(GXTexObj* mask, s32 x0, s32 y0, s32 x1, s32 y1, GXColor color, f32 u0, f32 v0, f32 u1, f32 v1);
void AudioVisualizerFree(void);
void AudioSettingsComputeSpeakerLevels(s32 mode, u8* levels);

#endif // WR_WRAUDIOVISUALIZER_H
