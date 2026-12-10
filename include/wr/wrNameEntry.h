#ifndef WR_WRNAMEENTRY_H
#define WR_WRNAMEENTRY_H

// Functions of wrNameEntry.c.

#include <dolphin.h>

void NameEntryInit(void);
void NameEntryEnd(void);
void NameEntryUpdate(void);
void NameEntryDraw(void);
void PasswordEntryInit(void);
void PasswordEntryEnd(void);
void PasswordEntryUpdate(void);
void PasswordEntryDraw(void);
void GenerateResultPasswordCode(void);
void PrepareEndOfChallengeStrings(void);
void EndOfChallengeScreenUpdate(void);
void DrawEndOfChallengeScreen(void);

#endif // WR_WRNAMEENTRY_H
