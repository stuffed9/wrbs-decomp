#ifndef WR_WAVEBG_H
#define WR_WAVEBG_H

// Functions of waveBG.c.

#include <dolphin.h>
#include <version.h>

// The directory of the loading screens and other full-screen TPLs on the disc
#if VERSION == VERSION_JPN
#define LOADSCR_DIR "LoadScJP"
#else
#define LOADSCR_DIR "LoadScr"
#endif

void WaveBGInit(void);
void WaveBGUpdate(void);
void WaveBGSpawnSweepingWaveFront(s32 arg0);
void WaveBGUpdateRippleEmitters(s32 count);
void WaveBGSpawnRandomDrops(s32 interval, s32 amplitude);
void WaveBGSimulateRippleGrid(void);
void WaveBGUpdateTitleScreen(void);
void WaveBGUpdateProgressiveScanPrompt(void);
void WaveBGUpdateLoadingScreen(void);
void WaveBGUpdateWaves(void);
void WaveBGDraw(void);
void DrawOceanWaterMeshStrip_800156f8(void);
void DrawScreenSpaceWaterOverlay(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, f32 refraction);
void DrawTexQuadOnWater(GXTexObj* tex, s32 alpha, GXColor tint, f32 x, f32 y, f32 w, f32 h, f32 rippleStrength);
void DrawTintedWaterEffectPanel_80016de8(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, GXColor tint0, GXColor tint1, f32 refraction);
void DrawScreenSpaceWaterTint(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, f32 refraction);
void DrawRippledTileOverlay(GXTexObj* glyphTex, s32 x, s32 y, s32 width, s32 height, s32 alpha, GXColor tintColor, GXTexObj* baseTex, f32 rippleStrength);
void WaveBG_DrawWaterMeshMaybe(void);
void WaveBGDrawVariantA(void);
void WaveBGDrawVariantB(void);
void WaveBGDrawVariantC(void);
void WaveBGDrawVariantD(void);
void WaveBG_AddRippleCircle(s32 x, s32 y, s32 radius, s32 strength);
void ShakeWaveBGWater(s32 x, s32 y, s32 radius, s32 strength);
void WaveBG_AddRippleRect(s32 x, s32 y, s32 w, s32 h, s32 strength);
void WaveBG_AddRippleFromTexture(s32 x, s32 y, s32 width, s32 height, s32 strength, GXTexObj* maskTex);
void WaveBG_SpawnSplashParticlesMaybe(s32 x, s32 y, s32 innerRadius, s32 outerRadius, s32 count, s32 sizeMin, s32 sizeMax, s32 amplitude, s32 life);
void WaveBGCrossfadeBGImage(GXTexObj* tex, s32 duration);
void SetupWaveBGPerspective(void);
void WaveBGEnd(void);
u32 RngStateRand(void);

extern u32 WaveBGStateFlags;
extern s16 WaveBGFadingOut;
extern s16 WaveBGActive; // 1 until the wave background has faded out


#endif // WR_WAVEBG_H
