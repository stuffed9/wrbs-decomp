#ifndef WR_WREFFECTS_H
#define WR_WREFFECTS_H

// Functions of wrEffects.c.

#include <dolphin.h>
#include <wr/animal.h>

void InitJetSkiWaterEffects(void);
void FreeJetSkiWaterEffectsTextures(void);
void UpdateJetSkiWaterEffects(void);
void DrawJetSkiWaterEffects(void);
void UpdateJetSkiWakes(void);
void DrawJetSkiWakes(void);
void UpdateJetSkiSprayParticles(void);
void DrawJetSkiSprayParticles(s8 opaque);
void UpdateJetSkiNozzleJet(void);
void DrawJetSkiNozzleJet(void);
void SpawnRetireSplashParticles(s16 player);
void SpawnAnimalSplashParticle(AnimalStruct* animal);
void UpdateRetireSplashParticles(void);
void DrawRetireSplashParticles(void);
void InitFireworks(void);
void FreeFireworks(void);
void UpdateFireworks(void);
void DrawFireworks(void);

extern s32 FireworksActive;

#endif // WR_WREFFECTS_H
