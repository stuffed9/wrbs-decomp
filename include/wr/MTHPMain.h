#ifndef WR_MTHPMAIN_H
#define WR_MTHPMAIN_H

// Functions of MTHPMain.c.

#include <dolphin.h>

typedef struct MTHPPlayer MTHPPlayer;

void THPMovieRequestStateMachineUnused(void);
void OnTHPMoviePartLoaded(s32 result, DVDFileInfo* fileInfo);
void OnTHPMovieFrameTableLoaded(s32 result, DVDFileInfo* fileInfo);
void OnTHPMovieHeaderLoaded(s32 result, DVDFileInfo* fileInfo);
void LoadTPHMovie(char* path, u8 flags);
void StartTHPMoviePlayback(void);
BOOL IsTHPMovieReadIdle(void);
void StopTHPMovieReadsAndPlayback(void);
void StopTHPVideoAndFree(void);
void THPMovieUpdate(void);
BOOL IsTHPMovieReadyToStart(void);
BOOL HasTHPMovieDecodedFrame(void);
void DrawTHPMovie(GXColor color);
BOOL IsTHPMovieInLast30Frames(void);
s32 GetTHPMovieCurrentFrame(void);
void THPCallback(s32 result, DVDFileInfo* fileInfo);
BOOL MTHPOpen(MTHPPlayer* p, char* path);
void THPCancelCallback(s32 result, DVDCommandBlock* block);
void THPCloseFileAndWait(MTHPPlayer* p);
void MTHPSetStreaming(MTHPPlayer* p, s32 streaming);
s32 MTHPCalcNeedMemory(MTHPPlayer* p);
void MTHPSetBuffer(MTHPPlayer* p, void* buf);
void MTHPDecodeCurrentFrame(MTHPPlayer* p);
void MTHPSetLoop(MTHPPlayer* p, s32 loop);
BOOL MTHPAdvanceFrameAndDecode(MTHPPlayer* p);
void MTHPStartPlayback(MTHPPlayer* p);
void MTHPResetPlaybackState(MTHPPlayer* p);
void MTHPReadNextFrameAsync(MTHPPlayer* p);
void MTHPDrawCurrentFrame(MTHPPlayer* p, s16 x, s16 y, GXColor color);

#endif // WR_MTHPMAIN_H
