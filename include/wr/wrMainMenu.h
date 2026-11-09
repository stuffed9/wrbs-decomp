#ifndef WR_WRMAINMENU_H
#define WR_WRMAINMENU_H

// Functions of wrMainMenu.c.

#include <dolphin.h>

// Not decompiled yet: these signatures come from their callers.
void GetCourseSfxEnvIdsMaybe_8009b9e0(s16 race, s16* waves, s16* weather);
void SetNextMenu(s32 menu, s32 unused);
void UpdateButtonBitmasks(void);
void MenuUpdate(void);
void MenuDraw(void);
void ResetGameModeMenuSettings(void);
void ResetCharacterAndControllerMenuSettings(void);

#endif // WR_WRMAINMENU_H
