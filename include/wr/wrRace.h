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

extern const s16 ChampionshipPointsPerRank[10];
extern const s16 ChampionshipQualifyingPoints[3][8];
extern s16 CourseVariantPerRace[10][8];
extern s16 ChampionshipStandings[3][8]; // finishing rank by difficulty and character
extern s32 ChampionshipScore[8];
extern s32 ChampionshipRaceTimes[8];
extern s32 SavedChampionshipCareerPoints[4];
extern s32 ChampionshipCareerPoints[4];
extern u8* WeatherForecast;
extern s16 NumChampionshipRaces; // 5, 6 or 7 by difficulty
extern s8 BestChampionshipRank[3];
extern s16 PlayerRetired;
extern s16 KeepCourseDataLoadedMaybe;
extern s16 ChampionshipWon;
extern s16 ChampionshipLost;
extern s16 EndOfRaceFrameCount;
extern s32 GameStateNonPausedFrameCounter;
extern s16 RaceControlModeMaybe;
extern s16 NumLaps;
extern s16 WeatherOrRaceIndex;
extern s16 ChampionshipPodiumFinishes[3];

#endif // WR_WRRACE_H
