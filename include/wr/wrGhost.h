#ifndef WR_WRGHOST_H
#define WR_WRGHOST_H

// Functions of wrGhost.c.

#include <dolphin.h>

void ClearLoadedGhost(void);
void KeepRecordedGhostAsLoadedGhost(void);
void InitTimeAttackGhost(void);
void UpdateTimeAttackGhost(void);
void UpdateGhostAnimal(void);
void DrawTimeAttackGhost(void);
void DrawAnimalModel(s16 animalIdx);
void GetGhostModelViewMtx(Mtx out, s16 idx);

#endif // WR_WRGHOST_H
