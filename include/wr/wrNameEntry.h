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

extern s16 NameEntryActive;
extern s32 PasswordBestLapIndex;
extern s32 PasswordBestLapTimeMs;
extern s32 PasswordTotalTimeMs;
extern s32 PasswordScore;
extern s16 PasswordScreenActive;
extern s16 PasswordAcceptedOrDolphinMode;
extern s16 PasswordWeather;
extern s16 PasswordCourse;
extern s16 PasswordDifficultyBits;
extern s16 PasswordGameKindBits;

#endif // WR_WRNAMEENTRY_H
