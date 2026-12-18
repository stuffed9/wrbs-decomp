#ifndef WR_WRPAD_H
#define WR_WRPAD_H

// Functions of wrPad.c.

#include <dolphin.h>
#include <wr/jetski.h>
#include <version.h>

void ResetControllerAssignments(void);
void PollPadsAndMapControllers(void);
#if VERSION == VERSION_JPN
void MapConnectedPads(void);
#endif
void CopyPadsToPlayerInputs(s32 unused);

extern s32 MultiplayerPortDroppedOut[PAD_MAX_CONTROLLERS];
extern s32 PlayerPadIdxMaybe[PAD_MAX_CONTROLLERS];
extern s32 PlayerPadChan[PAD_MAX_CONTROLLERS]; // pad channel of each player
extern PlayerInput PadPlayerInputs[PAD_MAX_CONTROLLERS];
extern u32 ResetComboStartRetrace;
extern u32 QuitComboStartRetrace;
extern s32 NumPads;
extern u8 AssignedPadChanMask;

#endif // WR_WRPAD_H
