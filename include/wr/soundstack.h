#ifndef WR_SOUNDSTACK_H
#define WR_SOUNDSTACK_H

// Functions of soundstack.c.

#include <dolphin.h>

typedef struct DgnGroupDesc DgnGroupDesc;
typedef struct SfxGroup SfxGroup;

// Not decompiled yet: these signatures come from their callers.
void LoadSoundBanksToAram(void);
void LoadSoundStateStack(u32 state, s32 arg);
void StopRaceSfxLoopGroups(void);
void ResumeRaceSfxLoopGroups(void);
void FreeRaceSoundGroups(void);
SfxGroup* LoadDgnGroup(DgnGroupDesc* desc);
void StopRainSfxLoop(void);
void ResumeRainSfxLoop(void);
void StopCourseSrmSfxLoopGroups(void);
void ResumeCourseSrmSfxLoopGroups(void);

#endif // WR_SOUNDSTACK_H
