#include "types.h"

void SystemAndGraphicsInit(s32 arg);
void MemCardSystemInit(void);
void ResetGameModeMenuSettings(void);

void BootInit(void) {
    SystemAndGraphicsInit(0);
    MemCardSystemInit();
    ResetGameModeMenuSettings();
}
