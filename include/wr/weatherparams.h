#ifndef WR_WEATHERPARAMS_H
#define WR_WEATHERPARAMS_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>

typedef struct WaterGradientStop {
    GXColor color; // 0x0
    f32 dist; // 0x4
} WaterGradientStop;

typedef struct WaterGradientParams {
    WaterGradientStop stops[3]; // 0x0
    f32 alphaScale; // 0x18
    f32 alphaRadius; // 0x1C
} WaterGradientParams;

typedef struct WeatherParams {
    f32 fogStartPerLap[4]; // 0x0
    f32 fogEndPerLap[4]; // 0x10
    f32 particleDensityPerLap[4]; // 0x20
    f32 domeColorBlendPerLap[4]; // 0x30
    f32 waterLightDistAttn[2]; // 0x40
    f32 waterBumpTexSizeU[2]; // 0x48
    f32 waterBumpTexSizeV[2]; // 0x50
    f32 refractionDistortion[2]; // 0x58
    u8 unk60[8]; // 0x60
    Vec windStart; // 0x68
    Vec windEnd; // 0x74
    Vec jetSkiLight0Pos; // 0x80
    Vec jetSkiLight1Pos; // 0x8C
    f32 skyRotationSpeed; // 0x98
    GXColor fogColorPerLap[4]; // 0x9C
    GXColor ambientColorPerLap[4]; // 0xAC
    GXColor jetSkiLight0Color[2]; // 0xBC
    GXColor jetSkiLight1Color[2]; // 0xC4
    GXColor jetSkiAmbientColor[2]; // 0xCC
    GXColor jetSkiMatColor[2]; // 0xD4
    GXColor waterLightColor[2]; // 0xDC
    GXColor waterAmbientColor[2]; // 0xE4
    GXColor rainTailAlphas[2]; // 0xEC
    GXColor rainHeadAlphas[2]; // 0xF4
    GXColor clearColor[2]; // 0xFC
    WaterGradientParams waterGradient[2]; // 0x104
    u32 domeColorRefVertex; // 0x144
    s32 lightningIntervalPerLap[4]; // 0x148
    s16 waveColorMinY; // 0x158
    s16 waveColorMaxY; // 0x15A
    GXColor waveColorLow; // 0x15C
    GXColor waveColorHigh; // 0x160
    u8 domeFlashLapTableIdx; // 0x164
    u8 unusedLapTableIdx; // 0x165
    u8 lightningBoltLapTableIdx; // 0x166
    u8 lightningBoltLap; // 0x167
    u8 envEffectAlphaPerLap[4]; // 0x168
    u8 soundParams[8]; // 0x16C
    u8 particleType; // 0x174
    u8 skyId; // 0x175
    u8 fogType; // 0x176
    u8 envEffectEnabled; // 0x177
    u8 waterReflectionEnabled; // 0x178
    u8 waterRefractionEnabled; // 0x179
    u8 waterBumpMappingEnabled; // 0x17A
    u8 unk17B; // 0x17B
    u8 jetSkiReflectionAlpha; // 0x17C
    u8 drawDomeLayers3to8; // 0x17D
    u8 drawDomeBase; // 0x17E
    u8 unk17F[129]; // 0x17F
} WeatherParams;

// Fails to compile (negative array size) when the size is wrong
typedef char WeatherParamsSizeCheck[sizeof(WeatherParams) == 0x200 ? 1 : -1];

#endif // WR_WEATHERPARAMS_H
