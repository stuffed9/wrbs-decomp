#ifndef WR_WRRACE_H
#define WR_WRRACE_H

// Functions of wrRace.c.

#include <dolphin.h>

s32 GetWeatherIndexForDifficulty(s16 difficulty, s32 weather);
void RaceStateInit(void);
void ConfigureRaceCourseAndRules(void);
void InitRaceSessionAndPlayers(void);
void RaceStateUpdate(void);
void DefaultStateUpdate(void);
void DefaultStateDraw(void);
void RaceStateDraw(void);
void DefaultStateEnd(void);
void UpdateRaceEnd(void);
void LoadCourseFilesAndRaceAssets(void);

#endif // WR_WRRACE_H
