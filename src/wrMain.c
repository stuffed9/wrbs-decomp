#include "types.h"
#include <wr/wrMain.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMemCard.h>

void BootInit(void) {
    SystemAndGraphicsInit(0);
    MemCardSystemInit();
    ResetGameModeMenuSettings();
}
