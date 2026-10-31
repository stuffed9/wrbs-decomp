#include <dolphin.h>
#include <dolphin/si.h>

// Reset button and the "quit race" button combo: shut down sound and graphics, then reset the console
// or go back to the menu.

// Not in the 2001-05 SDK headers
BOOL DVDCheckDisk(void);

void SndQuit(void);
void SndSilence(void);
void ShutdownMusicStreamBlocking(void);
void StopAllRumble(void);
void SetEndOfRacePhase(s32 phase);
void QuitRaceToMenu(void);

extern u32 ResetComboStartRetrace;
extern u32 QuitComboStartRetrace;
extern s16 TransitionStateMaybe;
extern u32 ScreenTransitionFlags;
extern s32 NextGameState;
extern s16 lbl_80691A9A;
extern s16 KeepCourseDataLoadedMaybe;
extern s32 lbl_80690FF0;

// Globals are laid out in reverse declaration order.
u8 ResetButtonLatched;
s16 SmthDvdCheckDiskFailed;

void CheckResetRequest(void) {
    s32 unused; // unused, needed for the stack frame size (type is a guess)
    u32 retrace = VIGetRetraceCount();

    if (!ResetButtonLatched) {
        ResetButtonLatched = OSGetResetButtonState();
    }
    // Reset when the reset button is released, or when the reset combo has been held for half a second
    if (!ResetButtonLatched || OSGetResetButtonState()) {
        if (ResetComboStartRetrace == 0 || retrace - ResetComboStartRetrace <= 30) {
            return;
        }
    }

    VISetBlack(TRUE);
    VIFlush();
    VIWaitForRetrace();
    SndQuit();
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
        OSResetSystem(OS_RESET_HOTRESET, 0, FALSE);
    } else {
        ShutdownMusicStreamBlocking();
        GXAbortFrame();
        LCDisable();
        OSResetSystem(OS_RESET_RESTART, 1, FALSE);
    }
}

BOOL CheckQuitRaceButtonCombo(void) {
    u32 retrace = VIGetRetraceCount();

    if (QuitComboStartRetrace && retrace - QuitComboStartRetrace > 30 && TransitionStateMaybe != 12 &&
        !(ScreenTransitionFlags & 0x80000000) && (NextGameState == 5 || NextGameState == 8 || NextGameState == 9) &&
        lbl_80691A9A == 0) {
        QuitRaceToMenu();
        return TRUE;
    }
    return FALSE;
}

void QuitRaceToMenu(void) {
    s32 unused; // unused, needed for the stack frame size (type is a guess)

    if (DVDCheckDisk() == 0) {
        VISetBlack(TRUE);
        VIFlush();
        VIWaitForRetrace();
        SndQuit();
        AISetStreamVolLeft(0);
        AISetStreamVolRight(0);
        AISetStreamPlayState(0);
        AIReset();
        ARQReset();
        ARReset();
        GXAbortFrame();
        LCDisable();
        OSResetSystem(OS_RESET_HOTRESET, 0, FALSE);
    } else {
        SndSilence();
        ShutdownMusicStreamBlocking();
        QuitComboStartRetrace = 0;
        SmthDvdCheckDiskFailed = 1;
        StopAllRumble();
        SetEndOfRacePhase(0);
        KeepCourseDataLoadedMaybe = 0;
        lbl_80690FF0 = 4;
        ScreenTransitionFlags = 0x40000000;
        TransitionStateMaybe = 12;
    }
}
