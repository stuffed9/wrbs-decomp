#include <dolphin.h>
#include <string.h>
#include <wr/jetski.h>
#include <wr/wrMain.h>
#include <wr/wrMainMenu.h>
#include <wr/wrPad.h>

// Controller polling: reads the pads, fixes up the sticks and the d-pad, and maps the connected controllers
// to players, so that player n's pad is PadStatus[n] afterwards.

// .sbss globals are laid out in reverse declaration order, but these .bss ones in declaration order.
u8 AssignedPadChanMask; // bit n: pad channel n is in use. 0xFF: not assigned, detect again on the next poll
s32 NumPads;
u32 QuitComboStartRetrace;
u32 ResetComboStartRetrace;

s32 MultiplayerPortDroppedOut[PAD_MAX_CONTROLLERS];
s32 PlayerPadIdxMaybe[PAD_MAX_CONTROLLERS];
s32 PlayerPadChan[PAD_MAX_CONTROLLERS]; // pad channel of each player
PlayerInput PadPlayerInputs[PAD_MAX_CONTROLLERS];

void ResetControllerAssignments(void) {
    AssignedPadChanMask = 0xFF;
    MultiplayerActiveControllerBitfield = 0;
    MultiplayerPortDroppedOut[0] = 0;
    MultiplayerPortDroppedOut[1] = 0;
    MultiplayerPortDroppedOut[2] = 0;
    MultiplayerPortDroppedOut[3] = 0;
}

void PollPadsAndMapControllers(void) {
    u32 i;
    u32 resetBits;
    u32 chan;

    PADRead(PadStatus);
    resetBits = 0;
    for (i = 0; i < PAD_MAX_CONTROLLERS; i++) {
        if (PadStatus[i].err == PAD_ERR_NO_CONTROLLER) {
            resetBits |= PAD_CHAN0_BIT >> i;
        }
    }
    if (resetBits) {
        PADReset(resetBits);
    }
    PADClamp(PadStatus);

    for (i = 0; i < PAD_MAX_CONTROLLERS; i++) {
        // Undo the dead zone that PADClamp took off
        if (PadStatus[i].stickX > 0) {
            PadStatus[i].stickX += 15;
        } else if (PadStatus[i].stickX < 0) {
            PadStatus[i].stickX -= 15;
        }
        if (PadStatus[i].stickY > 0) {
            PadStatus[i].stickY += 15;
        } else if (PadStatus[i].stickY < 0) {
            PadStatus[i].stickY -= 15;
        }
        // Opposite d-pad directions can't be held together
        if ((PadStatus[i].button & (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) == (PAD_BUTTON_LEFT | PAD_BUTTON_RIGHT)) {
            PadStatus[i].button ^= PAD_BUTTON_LEFT;
        }
        if ((PadStatus[i].button & (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) == (PAD_BUTTON_DOWN | PAD_BUTTON_UP)) {
            PadStatus[i].button ^= PAD_BUTTON_UP;
        }
    }

    // No assignment yet: every connected controller gets a player, in channel order
    if (AssignedPadChanMask == 0xFF) {
        NumPads = 0;
        AssignedPadChanMask = 0;
        for (i = 0; i < PAD_MAX_CONTROLLERS; i++) {
            if (PadStatus[i].err == PAD_ERR_NONE && !MultiplayerPortDroppedOut[i]) {
                AssignedPadChanMask |= 1 << i;
                PlayerPadIdxMaybe[NumPads] = NumPads;
                PlayerPadChan[NumPads] = i;
                NumPads++;
            }
        }
        for (i = NumPads; i < PAD_MAX_CONTROLLERS; i++) {
            PlayerPadIdxMaybe[i] = 0;
            PlayerPadChan[i] = 0;
        }
        if (NumPads == 0) {
            AssignedPadChanMask = 0xFF;
        }
    }

    if (AssignedPadChanMask != 0xFF) {
        // Multiplayer: the players are the controllers chosen in the menu
        if (MultiplayerActiveControllerBitfield) {
            AssignedPadChanMask = MultiplayerActiveControllerBitfield;
            NumPads = 0;
            for (i = 0; i < PAD_MAX_CONTROLLERS; i++) {
                if (AssignedPadChanMask & (1 << i)) {
                    NumPads++;
                }
            }
            chan = 0;
            for (i = 0; i < NumPads; i++) {
                while (!(AssignedPadChanMask & (1 << chan))) {
                    chan++;
                }
                PlayerPadChan[i] = chan;
                PlayerPadIdxMaybe[i] = i;
                chan++;
            }
            for (; i < PAD_MAX_CONTROLLERS; i++) {
                PlayerPadIdxMaybe[i] = 0;
                PlayerPadChan[i] = 0;
            }
        }

        // Move each player's pad to its player's slot, and clear the unused slots
        for (i = 0; i < NumPads; i++) {
            PadStatus[i] = PadStatus[PlayerPadChan[i]];
        }
        for (; i < PAD_MAX_CONTROLLERS; i++) {
            memset(&PadStatus[i], 0, sizeof(PADStatus));
            PadStatus[i].err = PAD_ERR_NO_CONTROLLER;
        }
    }

    // L + R + Start: quit the race (see CheckQuitRaceButtonCombo)
    if ((PadStatus[0].button & (PAD_BUTTON_START | PAD_TRIGGER_L | PAD_TRIGGER_R)) ==
        (PAD_BUTTON_START | PAD_TRIGGER_L | PAD_TRIGGER_R)) {
        PadStatus[0].button &= ~(PAD_BUTTON_START | PAD_TRIGGER_L | PAD_TRIGGER_R);
        if (QuitComboStartRetrace == 0) {
            QuitComboStartRetrace = VIGetRetraceCount();
        }
    } else {
        QuitComboStartRetrace = 0;
    }
    // B + X + Start: reset (see CheckResetRequest)
    if ((PadStatus[0].button & (PAD_BUTTON_START | PAD_BUTTON_X | PAD_BUTTON_B)) ==
        (PAD_BUTTON_START | PAD_BUTTON_X | PAD_BUTTON_B)) {
        PadStatus[0].button &= ~(PAD_BUTTON_START | PAD_BUTTON_X | PAD_BUTTON_B);
        if (ResetComboStartRetrace == 0) {
            ResetComboStartRetrace = VIGetRetraceCount();
        }
    } else {
        ResetComboStartRetrace = 0;
    }
}

#if VERSION == VERSION_JPN
// Gives a player to every connected controller that hasn't dropped out, in channel order, as
// PollPadsAndMapControllers does when it has no assignment yet.
void MapConnectedPads(void) {
    s32* idx;
    s32* chan;
    u32 i;

    NumPads = 0;
    AssignedPadChanMask = 0;
    idx = PlayerPadIdxMaybe;
    chan = PlayerPadChan;
    for (i = 0; i < PAD_MAX_CONTROLLERS; i++) {
        if (PadStatus[i].err == PAD_ERR_NONE && !MultiplayerPortDroppedOut[i]) {
            AssignedPadChanMask |= 1 << i;
            *idx++ = NumPads;
            *chan++ = i;
            NumPads++;
        }
    }
    for (i = NumPads; i < PAD_MAX_CONTROLLERS; i++) {
        PlayerPadIdxMaybe[i] = 0;
        PlayerPadChan[i] = 0;
    }
}
#endif

void CopyPadsToPlayerInputs(s32 unused) {
    int i;

    for (i = 0; i < NumPads; i++) {
        PadPlayerInputs[PlayerPadIdxMaybe[i]].prev = PreviousButtonBitfield[PlayerPadIdxMaybe[i]];
        PadPlayerInputs[PlayerPadIdxMaybe[i]].held = ButtonPressedBitfield[PlayerPadIdxMaybe[i]];
        PadPlayerInputs[PlayerPadIdxMaybe[i]].pressed = ButtonDownBitfield[PlayerPadIdxMaybe[i]];
        PadPlayerInputs[PlayerPadIdxMaybe[i]].released = ButtonUpBitfield[PlayerPadIdxMaybe[i]];
        PadPlayerInputs[PlayerPadIdxMaybe[i]].stickX = PadStatus[PlayerPadIdxMaybe[i]].stickX;
        PadPlayerInputs[PlayerPadIdxMaybe[i]].stickY = PadStatus[PlayerPadIdxMaybe[i]].stickY;
#if VERSION >= VERSION_USA
        PadPlayerInputs[PlayerPadIdxMaybe[i]].prev &= ~(PAD_BUTTON_START | PAD_BUTTON_UP | PAD_BUTTON_DOWN | PAD_BUTTON_RIGHT | PAD_BUTTON_LEFT);
        PadPlayerInputs[PlayerPadIdxMaybe[i]].held &= ~(PAD_BUTTON_START | PAD_BUTTON_UP | PAD_BUTTON_DOWN | PAD_BUTTON_RIGHT | PAD_BUTTON_LEFT);
        PadPlayerInputs[PlayerPadIdxMaybe[i]].pressed &= ~(PAD_BUTTON_START | PAD_BUTTON_UP | PAD_BUTTON_DOWN | PAD_BUTTON_RIGHT | PAD_BUTTON_LEFT);
        PadPlayerInputs[PlayerPadIdxMaybe[i]].released &= ~(PAD_BUTTON_START | PAD_BUTTON_UP | PAD_BUTTON_DOWN | PAD_BUTTON_RIGHT | PAD_BUTTON_LEFT);
#endif
    }
}
