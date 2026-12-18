#include <dolphin.h>
#include <dolphin/os.h>

#include "__os.h"
#include <version.h>

// This file is newer than the 2001-05 SDK: it is pikmin's OSResetSW.c
// (same OS revision), with its macros resolved for OS_BUILD_VERSION 20010719,
// and 20011112 in the VERSION_PAL blocks.

static OSResetCallback ResetCallback;
static BOOL Down;
static BOOL LastState;
static OSTime HoldUp;
static OSTime HoldDown;

void __OSResetSWInterruptHandler(__OSInterrupt interrupt, OSContext* context) {
    OSResetCallback callback;

    HoldDown = __OSGetSystemTime();
    while (__OSGetSystemTime() - HoldDown < OSMicrosecondsToTicks(100) && !(__PIRegs[0] & 0x10000)) {
        ;
    }
    if (!(__PIRegs[0] & 0x10000)) {
        LastState = Down = TRUE;
        __OSMaskInterrupts(0x200);
        if (ResetCallback) {
            callback = ResetCallback;
            ResetCallback = NULL;
            callback();
        }
    }
    __PIRegs[0] = 2;
}

OSResetCallback OSSetResetCallback(OSResetCallback callback) {
    BOOL enabled;
    OSResetCallback prevCallback;

    enabled = OSDisableInterrupts();
    prevCallback = ResetCallback;
    ResetCallback = callback;

    if (callback) {
        __PIRegs[0] = 2;
        __OSUnmaskInterrupts(0x200);
    } else {
        __OSMaskInterrupts(0x200);
    }
    OSRestoreInterrupts(enabled);
    return prevCallback;
}

#if VERSION >= VERSION_DEMO
extern OSTime __OSStartTime;
u8 GameChoice : 0x800030E3;

BOOL OSGetResetButtonState(void) {
    BOOL enabled;
    BOOL state;
    u32 reg;
    OSTime now;

    enabled = OSDisableInterrupts();

    now = __OSGetSystemTime();

    reg = __PIRegs[0];
    if (!(reg & 0x10000)) {
        if (!Down) {
            Down = TRUE;
            state = HoldUp ? TRUE : FALSE;
            HoldDown = now;
        } else {
            state = (HoldUp || (OSMicrosecondsToTicks(100) < now - HoldDown)) ? TRUE : FALSE;
        }
    } else if (Down) {
        Down = FALSE;
        state = LastState;
        if (state) {
            HoldUp = now;
        } else {
            HoldUp = 0;
        }
    } else if (HoldUp && (now - HoldUp < OSMillisecondsToTicks(40))) {
        state = TRUE;
    } else {
        state = FALSE;
        HoldUp = 0;
    }

    LastState = state;
#if VERSION == VERSION_DEMO
    // The demo's SDK (Sep 2001) adds the timed presses of GameChoice only to a released button
    if (!state && (GameChoice & 0x3F)) {
#else
    if (GameChoice & 0x3F) {
#endif
        OSTime fire = (GameChoice & 0x3F) * 60;
        fire = __OSStartTime + OSSecondsToTicks(fire);
        if (fire < now) {
            now -= fire;
            now = OSTicksToSeconds(now) / 2;
#if VERSION == VERSION_DEMO
            if ((now & 1) == 0 || Down) {
                state = TRUE;
            }
#else
            if ((now & 1) == 0) {
                state = TRUE;
            } else {
                state = FALSE;
            }
#endif
        }
    }

    OSRestoreInterrupts(enabled);
    return state;
}

BOOL OSGetResetSwitchState(void) {
    return OSGetResetButtonState();
}
#else
BOOL OSGetResetSwitchState(void) {
    BOOL enabled;
    BOOL state;
    u32 reg;

    enabled = OSDisableInterrupts();

    reg = __PIRegs[0];
    if (!(reg & 0x10000)) {
        if (!Down) {
            Down = TRUE;
            state = HoldUp ? TRUE : FALSE;
            HoldDown = __OSGetSystemTime();
        } else {
            state = (HoldUp || (OSMicrosecondsToTicks(100) < __OSGetSystemTime() - HoldDown)) ? TRUE : FALSE;
        }
    } else if (Down) {
        Down = FALSE;
        state = LastState;
        if (state) {
            HoldUp = __OSGetSystemTime();
        }
    } else if (HoldUp && (__OSGetSystemTime() - HoldUp < OSMillisecondsToTicks(40))) {
        state = TRUE;
    } else {
        state = FALSE;
        HoldUp = 0;
    }

    LastState = state;

    OSRestoreInterrupts(enabled);
    return state;
}
#endif
