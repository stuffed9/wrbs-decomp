#ifndef WR_WRGHOST_H
#define WR_WRGHOST_H

// Functions of wrGhost.c.

#include <dolphin.h>
#include <wr/replayghost.h>

void ClearLoadedGhost(void);
void KeepRecordedGhostAsLoadedGhost(void);
void InitTimeAttackGhost(void);
void UpdateTimeAttackGhost(void);
void UpdateGhostAnimal(void);
void DrawTimeAttackGhost(void);
void DrawAnimalModel(s16 animalIdx);
void GetGhostModelViewMtx(Mtx out, s16 idx);

extern ReplayGhostAnimal TimeAttackGhost;
extern s32 IsGhostDataLoadedMaybe;
extern ReplayGhostPoint* LoadedGhostPoints; // TODO: points at LoadedReplayGhostData (0x2000 bytes)
extern s16 LoadedGhostCourseId;
extern s16 LoadedGhostWeather;
extern s16 LoadedGhostDifficulty;
extern s16 LoadedGhostGameKind;
extern s32 LoadedGhostTotalTimeMs;
extern s32 GhostDataFinished;
extern s32 GhostModeMaybe;
extern s32 NumGhostPoints;

#endif // WR_WRGHOST_H
