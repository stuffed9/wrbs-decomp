#ifndef WR_WRWEATHER_H
#define WR_WRWEATHER_H

// Functions of wrWeather.c.

#include <dolphin.h>

void InitWeatherParticleTextures(void);
void LoadWeatherParamsFromARAM(s32 course, s32 weather);
void SetWeather(s16 course, s16 weather);
void FreeCourseWeatherData(void);
void UpdateWeatherByLapProgress(void);
void DrawRace_Sky(void);
void DrawEnvironmentEffects(void);
void UpdateSunVisibility(void);

#endif // WR_WRWEATHER_H
