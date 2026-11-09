#ifndef WR_WRSAVEDATA_H
#define WR_WRSAVEDATA_H

// Functions of wrSaveData.c.

#include <dolphin.h>

void ResetGameDataToDefaults(void);
void LoadGameDataFromSaveSlot(void);
void StoreGameDataToSaveSlot(void);
void SaveGhostToCard(void);

#endif // WR_WRSAVEDATA_H
