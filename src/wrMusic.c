#include <dolphin.h>
#include <string.h>
#include <stdlib.h>
#include "placeholder.h"
#include <wr/wrMusic.h>

// Background music streamed from disc with the DVD streaming audio feature (AI stream).
// One track plays at a time. A request while another track plays is parked as "pending",
// the playing track is faded out, and the pending one starts when it has stopped.

#define MAX_MUSIC_TRACKS 60

// MusicStream.state
#define MUSIC_IDLE 0
#define MUSIC_OPENING 1 // DVDPrepareStreamAsync in flight
#define MUSIC_PLAYING 2
#define MUSIC_OPENING_PAUSED 3
#define MUSIC_PAUSED 4
#define MUSIC_FADING_IN 5
#define MUSIC_FADING_OUT 6
#define MUSIC_STOPPING 7 // DVDCancelStreamAsync in flight

// MusicStream.statusQueryState
#define MUSIC_QUERY_IDLE 0
#define MUSIC_QUERY_PENDING 1
#define MUSIC_QUERY_DONE 2

typedef struct MusicFlags {
    s16 loop;
    s16 startPaused;
} MusicFlags;

// What DVDGetStreamErrorStatus returns, byte 3 is nonzero while the stream is playing
typedef union MusicStreamStatus {
    s32 word;
    u8 byte[4];
} MusicStreamStatus;

typedef struct MusicRequest {
    s32 fadeFrames;
    s32 volume;
    s32 fileIdx;
    MusicFlags flags;
} MusicRequest;

typedef struct MusicStream {
    s32 fileIdxToDvdEntry[MAX_MUSIC_TRACKS]; // 0x0
    char filePath[MAX_MUSIC_TRACKS][0x20];   // 0xF0
    u8 trackToFileIdx[MAX_MUSIC_TRACKS];     // 0x870, track order, shuffled by ShuffleMusicTracks
    DVDFileInfo fileInfo;                    // 0x8AC
    MusicStreamStatus audioStatus;           // 0x8E8
    volatile s32 statusQueryState;           // 0x8EC
    s32 numTracks;                           // 0x8F0
    MusicRequest cur;                        // 0x8F4
    MusicRequest pending;                    // 0x904, fileIdx -1 when nothing is queued
    s32 fadeStep;                            // 0x914
    s32 streamVolume;                        // 0x918
    volatile s32 state;                      // 0x91C
    s32 stateBeforePause;                    // 0x920
} MusicStream;

extern s32 MusicVolSetting;
extern u8* MusicFileDefaultVolumes;
extern s8 MenuMusicTrackIdMaybe;

s32* ActiveVolSettingPtr = &MusicVolSetting;
s32 MusicStreamStatusPollCounter;

static MusicStream Music;

// TODO: the original spills result to the stack (a local MusicStreamStatus, copied into audioStatus) and
// ends with a dead signed compare of it against 0 (eqv/subfc/addze); no spelling matched it yet.
// The sequence is MWCC's ELESS (`v < 0`) in InstrSelection.c: a local MusicStreamStatus and a trailing
// `status.word < 0;` produce it, but reload the local twice and put it at 0x10 (original: one load, 0x8).
// Tried: the other compares, `*(MusicStreamStatus*)&result`, the compare before the state store, inlines
// taking the status or the result and returning the compare.
void OnMusicStreamStatusFetched(s32 result, DVDCommandBlock* block) {
    Music.audioStatus.word = result;
    Music.statusQueryState = MUSIC_QUERY_DONE;
}

void MusicStreamNopCallback(s32 result, DVDCommandBlock* block) {
}

void OnMusicStreamPrepared(s32 result, DVDFileInfo* fileInfo) {
    s32 prevState;

    if (result == 0) {
        if (Music.state != MUSIC_FADING_OUT) {
            prevState = Music.state;
            Music.state = MUSIC_FADING_IN;
            UpdateMusicFadeIn();
            if (Music.cur.flags.startPaused == 0 && prevState != MUSIC_OPENING_PAUSED) {
                AISetStreamPlayState(1);
            } else {
                PauseMusicStream();
            }
            Music.cur.flags.startPaused = 0;
            if (Music.cur.flags.loop == 0) {
                DVDStopStreamAtEndAsync(&fileInfo->cb, MusicStreamNopCallback);
            }
        }
        Music.cur.flags.startPaused = 0;
    }
}

void OnMusicStreamCancelled(s32 result, DVDCommandBlock* block) {
    MenuMusicTrackIdMaybe = 1;
    if (result == 0) {
        DVDClose(&Music.fileInfo);
        AISetStreamPlayState(0);
        Music.state = MUSIC_IDLE;
        Music.cur.fileIdx = -1;
        if (Music.pending.fileIdx >= 0) {
            StartPendingMusic();
        }
    }
}

// TODO: the PAD_STACK(8) in this function, UpdateMusicStream and ShutdownMusicStreamBlocking is the frame space of
// the inlined OnMusicStreamCancelled(0, NULL): it only appears when the result argument is a variable
void UpdateMusicFadeOutAndStop(void) {
    BOOL level;

    PAD_STACK(8);
    if (Music.fadeStep <= 0) {
        level = OSDisableInterrupts();
        if (Music.statusQueryState == MUSIC_QUERY_PENDING || Music.state == MUSIC_OPENING) {
            OSRestoreInterrupts(level);
        } else {
            OSRestoreInterrupts(level);
            Music.audioStatus.word = 0;
            Music.audioStatus.byte[3] = 1;
            if (Music.fadeStep < 0 && Music.fadeStep == -1) {
                Music.fadeStep = 0;
                Music.audioStatus.word = DVDGetStreamErrorStatus(&Music.fileInfo.cb);
            }
            Music.streamVolume = 0;
            AISetStreamVolLeft(Music.streamVolume * *ActiveVolSettingPtr >> 7);
            AISetStreamVolRight(Music.streamVolume * *ActiveVolSettingPtr >> 7);
            Music.state = MUSIC_STOPPING;
            if (Music.audioStatus.byte[0] != 0 || Music.audioStatus.byte[1] != 0 || Music.audioStatus.byte[3] == 0) {
                OnMusicStreamCancelled(0, NULL);
            } else if (DVDCancelStreamAsync(&Music.fileInfo.cb, OnMusicStreamCancelled) == 0) {
                OnMusicStreamCancelled(0, NULL);
            }
        }
    } else {
        Music.fadeStep--;
        Music.streamVolume = Music.fadeStep * Music.cur.volume / Music.cur.fadeFrames;
        AISetStreamVolLeft(Music.streamVolume * *ActiveVolSettingPtr >> 7);
        AISetStreamVolRight(Music.streamVolume * *ActiveVolSettingPtr >> 7);
    }
}

void UpdateMusicFadeIn(void) {
    if (Music.fadeStep >= Music.cur.fadeFrames) {
        Music.streamVolume = Music.cur.volume;
        Music.state = MUSIC_PLAYING;
    } else {
        Music.fadeStep++;
        Music.streamVolume = Music.fadeStep * Music.cur.volume / Music.cur.fadeFrames;
    }
    AISetStreamVolLeft(Music.streamVolume * *ActiveVolSettingPtr >> 7);
    AISetStreamVolRight(Music.streamVolume * *ActiveVolSettingPtr >> 7);
}

void StartPendingMusic(void) {
    Music.cur = Music.pending;
    Music.pending.fileIdx = -1;
    Music.fadeStep = 0;
    Music.streamVolume = 0;
    Music.pending.flags.loop = 0;
    DVDFastOpen(Music.fileIdxToDvdEntry[Music.cur.fileIdx], &Music.fileInfo);
    Music.state = MUSIC_OPENING;
    DVDPrepareStreamAsync(&Music.fileInfo, 0, 0, OnMusicStreamPrepared);
}

void InitMusicStreamState(void) {
    s32 i;

    memset(&Music, 0, sizeof(Music));
    Music.pending.fileIdx = -1;
    Music.cur.fileIdx = -1;
    Music.state = MUSIC_IDLE;
    AISetStreamVolLeft(0);
    AISetStreamVolRight(0);
    for (i = 0; i < MAX_MUSIC_TRACKS; i++) {
        Music.trackToFileIdx[i] = i;
    }
}

int AddMusicTrack(char* filePath) {
    int idx;

    if (Music.numTracks >= MAX_MUSIC_TRACKS) {
        return -1;
    }
    strncpy(Music.filePath[Music.numTracks], filePath, 0x20);
    Music.fileIdxToDvdEntry[Music.numTracks] = DVDConvertPathToEntrynum(Music.filePath[Music.numTracks]);
    idx = Music.numTracks;
    Music.numTracks++;
    return idx;
}

int RegisterMusicTrack(char* filePath, int fileIdx) {
    if (fileIdx >= Music.numTracks) {
        int idx = AddMusicTrack(filePath);
        return idx;
    }
    if (Music.numTracks >= MAX_MUSIC_TRACKS) {
        return -1;
    }
    strncpy(Music.filePath[fileIdx], filePath, 0x20);
    Music.fileIdxToDvdEntry[fileIdx] = DVDConvertPathToEntrynum(Music.filePath[fileIdx]);
    return fileIdx;
}

int FindMusicTrackByPath(char* filePath) {
    int i;

    for (i = 0; i < Music.numTracks; i++) {
        if (strncmp(Music.filePath[Music.trackToFileIdx[i]], filePath, 0x20) == 0) {
            return i;
        }
    }
    return -1;
}

int GetMusicTrackFileIdx(int trackIdx) {
    if (trackIdx < 0 || trackIdx >= Music.numTracks) {
        return -1;
    }
    return Music.trackToFileIdx[trackIdx];
}

// TODO: registers differ: the original keeps fileIdx in r9 and the &pending.fileIdx pointer in r8
// Tried: u8/s16 fileIdx, the declarations swapped, fileIdx assigned after the DVD entry check,
// GetMusicTrackFileIdx, rewrite_search, 3 minutes of permuter.
void PlayMusicStream(int trackIdx, int volume, int fadeInFrames, int flags) {
    int fileIdx;
    int queueOnly;

    if (trackIdx < 0 || trackIdx >= Music.numTracks) {
        return;
    }
    fileIdx = Music.trackToFileIdx[trackIdx];
    if (Music.fileIdxToDvdEntry[fileIdx] < 0) {
        return;
    }
    if (volume < 0) {
        volume = MusicFileDefaultVolumes[fileIdx];
    }
    if (fileIdx == Music.cur.fileIdx && volume == Music.cur.volume &&
        ((Music.state >= MUSIC_OPENING && Music.state <= MUSIC_FADING_IN) || Music.state == MUSIC_OPENING_PAUSED)) {
        return;
    }
    Music.pending.flags.startPaused = flags & 0x4000;
    queueOnly = flags & 0x8000;
    flags &= ~0xC000;
    if (Music.pending.fileIdx >= 0) {
        queueOnly = 0;
    }
    Music.pending.fileIdx = fileIdx;
    Music.pending.fadeFrames = fadeInFrames;
    Music.pending.volume = volume;
    Music.pending.flags.loop = flags;
    if (queueOnly == 0) {
        if (Music.state == MUSIC_IDLE) {
            StartPendingMusic();
        } else {
            FadeOutMusic(0);
        }
    }
}

char* GetMusicTrackFilePath(int trackIdx) {
    if (trackIdx < 0 || trackIdx >= Music.numTracks) {
        return "";
    }
    return Music.filePath[Music.trackToFileIdx[trackIdx]];
}

int GetPlayingMusicFileIdx(void) {
    if (Music.state == MUSIC_PLAYING) {
        return Music.cur.fileIdx;
    }
    return -1;
}

void UpdateMusicStream(void) {
    PAD_STACK(8);
    switch (Music.state) {
    case MUSIC_PLAYING:
        if (Music.pending.fileIdx >= 0) {
            Music.cur.fadeFrames = 0;
            Music.fadeStep = 0;
            Music.state = MUSIC_FADING_OUT;
        } else {
            MusicStreamStatusPollCounter++;
            if (Music.statusQueryState == MUSIC_QUERY_DONE) {
                if (Music.audioStatus.word < 0 || Music.audioStatus.byte[3] == 0 || Music.audioStatus.byte[0] != 0 ||
                    Music.audioStatus.byte[1] != 0) {
                    if (Music.cur.flags.loop == 0) {
                        OnMusicStreamCancelled(0, NULL);
                    } else {
                        Music.pending = Music.cur;
                        Music.pending.fadeFrames = 0;
                        OnMusicStreamCancelled(0, NULL);
                    }
                }
                Music.statusQueryState = MUSIC_QUERY_IDLE;
            } else if ((MusicStreamStatusPollCounter & 0xF) == 0 && Music.state == MUSIC_PLAYING &&
                       Music.statusQueryState == MUSIC_QUERY_IDLE) {
                Music.statusQueryState = MUSIC_QUERY_PENDING;
                DVDGetStreamErrorStatusAsync(&Music.fileInfo.cb, OnMusicStreamStatusFetched);
            }
        }
        break;
    case MUSIC_PAUSED:
        break;
    case MUSIC_FADING_IN:
        UpdateMusicFadeIn();
        break;
    case MUSIC_FADING_OUT:
        UpdateMusicFadeOutAndStop();
        break;
    case MUSIC_OPENING_PAUSED:
        PauseMusicStream();
        break;
    }
}

void PauseMusicStream(void) {
    BOOL level;

    if (Music.state == MUSIC_PAUSED) {
        return;
    }
    level = OSDisableInterrupts();
    if (Music.state == MUSIC_OPENING || Music.state == MUSIC_STOPPING) {
        Music.state = MUSIC_OPENING_PAUSED;
    }
    OSRestoreInterrupts(level);
    if (Music.state != MUSIC_OPENING_PAUSED && Music.state > MUSIC_OPENING && Music.state < MUSIC_STOPPING) {
        Music.stateBeforePause = Music.state;
        Music.state = MUSIC_PAUSED;
        AISetStreamVolLeft(0);
        AISetStreamVolRight(0);
        AISetStreamPlayState(0);
    }
}

void ResumeMusicStream(void) {
    if (Music.state != MUSIC_IDLE) {
        Music.state = Music.stateBeforePause;
        ApplyMusicStreamVolume();
        AISetStreamPlayState(1);
    }
}

void FadeOutMusic(int frames) {
    BOOL level;

    level = OSDisableInterrupts();
    Music.state; // TODO: a dead volatile read, maybe left by a stripped debug macro
    if (Music.state > MUSIC_IDLE && Music.state < MUSIC_FADING_OUT) {
        if (Music.cur.flags.loop == 0) {
            Music.fadeStep = -1;
        } else {
            Music.fadeStep = frames;
        }
        Music.cur.fadeFrames = frames;
        Music.state = MUSIC_FADING_OUT;
    }
    OSRestoreInterrupts(level);
}

void ShutdownMusicStreamBlocking(void) {
    PAD_STACK(8);
    AISetStreamVolLeft(0);
    AISetStreamVolRight(0);
    while (Music.state == MUSIC_STOPPING) {
    }
    if (Music.state != MUSIC_IDLE) {
        while (Music.state == MUSIC_OPENING) {
        }
        AISetStreamVolLeft(0);
        AISetStreamVolRight(0);
        Music.pending.fileIdx = -1;
        Music.audioStatus.word = DVDGetStreamErrorStatus(&Music.fileInfo.cb);
        Music.state = MUSIC_STOPPING;
        if (Music.audioStatus.byte[0] != 0 || Music.audioStatus.byte[1] != 0 || Music.audioStatus.byte[3] == 0) {
            OnMusicStreamCancelled(0, NULL);
        } else if (DVDCancelStreamAsync(&Music.fileInfo.cb, OnMusicStreamCancelled) == 0) {
            OnMusicStreamCancelled(0, NULL);
        }
        while (Music.state == MUSIC_STOPPING) {
        }
    }
}

void ApplyMusicStreamVolume(void) {
    AISetStreamVolLeft(Music.streamVolume * *ActiveVolSettingPtr >> 7);
    AISetStreamVolRight(Music.streamVolume * *ActiveVolSettingPtr >> 7);
}

// Resets the track order to 0..59, then shuffles the first numTracks entries.
// Returns the file index of the track that was playing (track), or -1 for track == -2.
// TODO: when that track isn't found the original falls off the end without a return (r3 holds the last rand())
int ShuffleMusicTracks(int track) {
    s32 i;
    u8 curFileIdx;
    u8 tmp;
    s32 j;
    s32 r;

    curFileIdx = -1;
    if (track >= 0 && track < Music.numTracks) {
        curFileIdx = Music.trackToFileIdx[track];
    }
    for (i = 0; i < MAX_MUSIC_TRACKS; i++) {
        Music.trackToFileIdx[i] = i;
    }
    if (track == -2) {
        return -1;
    }
    for (i = 0; i < Music.numTracks; i++) {
        tmp = Music.trackToFileIdx[i];
        r = rand();
        j = r % (Music.numTracks - i);
        Music.trackToFileIdx[i] = Music.trackToFileIdx[i + j];
        Music.trackToFileIdx[i + j] = tmp;
    }
    for (i = 0; i < Music.numTracks; i++) {
        if (Music.trackToFileIdx[i] == curFileIdx) {
            return Music.trackToFileIdx[i];
        }
    }
}

BOOL IsMusicStreamIdle(void) {
    return Music.state == MUSIC_IDLE;
}

BOOL IsMusicStreamPaused(void) {
    return Music.state == MUSIC_PAUSED;
}

void SetActiveVolSettingPtr(s32* ptr) {
    ActiveVolSettingPtr = ptr;
}
