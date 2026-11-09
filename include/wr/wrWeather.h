#ifndef WR_WRWEATHER_H
#define WR_WRWEATHER_H

// Functions of wrWeather.c.

#include <dolphin.h>

// Not decompiled yet: these signatures come from their callers.
void LoadWeatherParamsFromARAM(s16 course, s16 weather);
void SetWeather(s16 course, s16 weather);
void FreeCourseWeatherData(void);
void UpdateWeatherByLapProgress(void);
void DrawRace_Sky(void);
void DrawEnvironmentEffects(void);
void UpdateSunVisibility(void);

#endif // WR_WRWEATHER_H
