#ifndef WR_WRRUMBLE_H
#define WR_WRRUMBLE_H

// Functions of wrRumble.c.

#include <dolphin.h>

typedef struct JetSki JetSki;

void InitRumble(void);
void UpdateRumble(void);
void PauseGame(void);
void ResumeRumbleAfterPause(void);
void StopAllRumble(void);
void AddRumble(s32 player, s32 intensity, s32 decay);
void StartTurboRumble(int player);
void UpdateRumbleFromImpacts(s32 player, JetSki* jetSki);

extern s32 RumbleEnabledMaybe;

#endif // WR_WRRUMBLE_H
