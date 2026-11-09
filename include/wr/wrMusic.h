#ifndef WR_WRMUSIC_H
#define WR_WRMUSIC_H

// Functions of wrMusic.c.

#include <dolphin.h>

void OnMusicStreamStatusFetched(s32 result, DVDCommandBlock* block);
void MusicStreamNopCallback(s32 result, DVDCommandBlock* block);
void OnMusicStreamPrepared(s32 result, DVDFileInfo* fileInfo);
void OnMusicStreamCancelled(s32 result, DVDCommandBlock* block);
void UpdateMusicFadeOutAndStop(void);
void UpdateMusicFadeIn(void);
void StartPendingMusic(void);
void InitMusicStreamState(void);
int AddMusicTrack(char* filePath);
int RegisterMusicTrack(char* filePath, int fileIdx);
int FindMusicTrackByPath(char* filePath);
int GetMusicTrackFileIdx(int trackIdx);
void PlayMusicStream(int trackIdx, int volume, int fadeInFrames, int flags);
char* GetMusicTrackFilePath(int trackIdx);
int GetPlayingMusicFileIdx(void);
void UpdateMusicStream(void);
void PauseMusicStream(void);
void ResumeMusicStream(void);
void FadeOutMusic(int frames);
void ShutdownMusicStreamBlocking(void);
void ApplyMusicStreamVolume(void);
int ShuffleMusicTracks(int track);
BOOL IsMusicStreamIdle(void);
BOOL IsMusicStreamPaused(void);
void SetActiveVolSettingPtr(s32* ptr);

#endif // WR_WRMUSIC_H
