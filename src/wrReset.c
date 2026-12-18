#include <dolphin.h>
#include <dolphin/si.h>
#include "placeholder.h"
#include <musyx.h>
#include <wr/wrMain.h>
#include <wr/wrMemCard.h>
#include <wr/wrMusic.h>
#include <wr/wrPad.h>
#include <wr/wrRace.h>
#include <wr/wrReplay.h>
#include <wr/wrReset.h>
#include <wr/wrRumble.h>
#include <wr/wrTransition.h>
#include <version.h>

// Reset button and the "quit race" button combo: shut down sound and graphics, then reset the console
// or go back to the menu.

// Globals are laid out in reverse declaration order.
u8 ResetButtonLatched;
s16 SmthDvdCheckDiskFailed;

void CheckResetRequest(s32 unused) {
    u32 retrace = VIGetRetraceCount();

    PAD_STACK(4);

    if (!ResetButtonLatched) {
        ResetButtonLatched = OSGetResetSwitchState();
    }
    // Reset when the reset button is released, or when the reset combo has been held for half a second
    if (!ResetButtonLatched || OSGetResetSwitchState()) {
        if (ResetComboStartRetrace == 0 || retrace - ResetComboStartRetrace <= 30) {
            return;
        }
    }

    VISetBlack(TRUE);
    VIFlush();
    VIWaitForRetrace();
    sndQuit();
    AISetStreamVolLeft(0);
    AISetStreamVolRight(0);
    AISetStreamPlayState(0);
    AIReset();
    ARQReset();
    ARReset();
    PADRecalibrate(PAD_CHAN0_BIT | PAD_CHAN1_BIT | PAD_CHAN2_BIT | PAD_CHAN3_BIT);
    if (DVDCheckDisk() == 0) {
        GXAbortFrame();
        LCDisable();
#if VERSION == VERSION_DEMO
        OSResetSystem(OS_RESET_RESTART, 0, FALSE);
#else
        OSResetSystem(OS_RESET_HOTRESET, 0, FALSE);
#endif
    } else {
        ShutdownMusicStreamBlocking();
        GXAbortFrame();
        LCDisable();
#if VERSION == VERSION_DEMO
        OSResetSystem(OS_RESET_RESTART, 0, FALSE);
#elif VERSION == VERSION_PAL
        OSResetSystem(OS_RESET_HOTRESET, 0, FALSE);
#else
        OSResetSystem(OS_RESET_RESTART, 1, FALSE);
#endif
    }
}

BOOL CheckQuitRaceButtonCombo(void) {
    u32 retrace = VIGetRetraceCount();

    if (QuitComboStartRetrace && retrace - QuitComboStartRetrace > 30 && TransitionStateMaybe != 12 &&
        !(ScreenTransitionFlags & 0x80000000) && (NextGameState == 5 || NextGameState == 8 || NextGameState == 9) &&
        MemCardBusy == 0) {
        QuitRaceToMenu();
        return TRUE;
    }
    return FALSE;
}

void QuitRaceToMenu(void) {
    PAD_STACK(4);

    if (DVDCheckDisk() == 0) {
        VISetBlack(TRUE);
        VIFlush();
        VIWaitForRetrace();
        sndQuit();
        AISetStreamVolLeft(0);
        AISetStreamVolRight(0);
        AISetStreamPlayState(0);
        AIReset();
        ARQReset();
        ARReset();
        GXAbortFrame();
        LCDisable();
#if VERSION == VERSION_DEMO
        OSResetSystem(OS_RESET_RESTART, 0, FALSE);
#else
        OSResetSystem(OS_RESET_HOTRESET, 0, FALSE);
#endif
    } else {
        sndSilence();
        ShutdownMusicStreamBlocking();
        QuitComboStartRetrace = 0;
        SmthDvdCheckDiskFailed = 1;
        StopAllRumble();
        SetEndOfRacePhase(0);
        KeepCourseDataLoadedMaybe = 0;
        GameStateAfterTransition = 4;
        ScreenTransitionFlags = 0x40000000;
        TransitionStateMaybe = 12;
    }
}
