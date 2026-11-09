#ifndef WR_WRFREEROAM_H
#define WR_WRFREEROAM_H

// Functions of wrFreeRoam.c.

#include <dolphin.h>

void LoadFreeRoamMapTPL(s32 course);
void InitFreeRoamMap(void);
void EndFreeRoamMap(void);
void UpdateFreeRoamMapIconRotation(void);
void DrawFreeRoamMapMaybe(s32 y);
void DrawFreeRoamCompass(s32 y);

#endif // WR_WRFREEROAM_H
