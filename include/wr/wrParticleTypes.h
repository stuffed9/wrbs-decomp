#ifndef WR_WRPARTICLETYPES_H
#define WR_WRPARTICLETYPES_H

// Functions of wrParticleTypes.c.

#include <dolphin.h>

typedef struct ParticleSystem ParticleSystem;

void UnknownEmptyParticleFunction(ParticleSystem* ps);
void RespawnRainParticles(ParticleSystem* ps);
void MoveRainParticles(ParticleSystem* ps);
void DrawRainParticles(ParticleSystem* ps);
void RespawnSnowParticles(ParticleSystem* ps);
void MoveSnowParticles(ParticleSystem* ps);
void DrawSnowParticles(ParticleSystem* ps);
void RespawnTumblingParticles(ParticleSystem* ps);
void MoveTumblingParticles(ParticleSystem* ps);
void DrawTumblingParticles(ParticleSystem* ps);
void SpawnJetSkiSparkleParticles(ParticleSystem* ps);
void AgeJetSkiSparkleParticles(ParticleSystem* ps);
void DrawJetSkiSparkleParticles(ParticleSystem* ps);
void LaunchPSFireworkShells(ParticleSystem* ps);
void UpdatePSFireworks(ParticleSystem* ps);
void DrawPSFireworks(ParticleSystem* ps);
void InitSplashParticles(ParticleSystem* ps);
void CopyPrevSplashParticleBufs(ParticleSystem* ps);
void UpdateSplashParticles(ParticleSystem* ps);
void DrawSplashParticles(ParticleSystem* ps);

#endif // WR_WRPARTICLETYPES_H
