#ifndef WR_WRWEATHER_H
#define WR_WRWEATHER_H

// Functions of wrWeather.c.

#include <dolphin.h>
#include <wr/particle.h>
#include <wr/weatherparams.h>

void InitWeatherParticleTextures(void);
void LoadWeatherParamsFromARAM(s32 course, s32 weather);
void SetWeather(s16 course, s16 weather);
void FreeCourseWeatherData(void);
void UpdateWeatherByLapProgress(void);
void DrawRace_Sky(void);
void DrawEnvironmentEffects(void);
void UpdateSunVisibility(void);

extern Vec SunDirection;
extern Vec WeatherWind;
extern GXColor FogColor;
extern GXColor JetSkiLight0Color[2];
extern GXColor JetSkiAmbientColor;
extern GXColor JetSkiMatColor;
extern s32 CurFogType;
extern f32 FogEndZ;
extern f32 FogStartZ;
extern f32 RaceProgress; // progress of the race, 0 to 1
extern ParticleSystem* WeatherParticleSystem;
extern WeatherParams* CurWeatherParams;
extern s32 WeatherBinARAMAddr;

#endif // WR_WRWEATHER_H
