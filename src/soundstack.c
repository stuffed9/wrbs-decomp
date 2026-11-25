#include <string.h>
#include <dolphin.h>
#include <musyx.h>
#include "placeholder.h"
#include <wr/gamekind.h>
#include <wr/soundstack.h>
#include <wr/wrMusic.h>
#include <wr/wrRaceSfx.h>
#include <wr/wrSndArchive.h>
#include <wr/wrSongBank.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrSpatialSound.h>

// The sound state stack: which MusyX groups (.stk files) are loaded for each game state.

// One group of a state file.
typedef struct StackFileEntry {
    char name[0x1F]; // 0x0
    u8 groupId;      // 0x1F
} StackFileEntry;

typedef struct StackFile {
    u32 count;                // 0x0
    StackFileEntry entries[1]; // 0x4
} StackFile;

// What a group file holds, as offsets from its start.
typedef struct SoundGroupFile {
    u32 unk0;
    u32 poolOffset;     // 0x4
    u32 poolSize;       // 0x8
    u8 unkC[0x2C - 0xC];
    u32 projectOffset;  // 0x2C
    u32 projectSize;    // 0x30
    u8 unk34[0x54 - 0x34];
    u32 sampDirOffset;  // 0x54
    u32 sampDirSize;    // 0x58
    u8 unk5C[0x7C - 0x5C];
    u32 samplesOffset;  // 0x7C
} SoundGroupFile;

typedef struct SoundStackSlot {
    s8 groupId;     // 0x0
    char name[0x13]; // 0x1
    void* pool;     // 0x14
    void* project;  // 0x18
    void* sampDir;  // 0x1C
} SoundStackSlot;

// A group file that is being loaded in the background.
typedef struct PendingSoundGroup {
    SoundGroupFile* file;  // 0x0
    s32 stackIdx;          // 0x4
    StackFileEntry entry;  // 0x8
} PendingSoundGroup;

typedef struct StateFileEntry {
    char* stkName;
    char* songBank;
} StateFileEntry;

typedef struct AramSndFile {
    char* name;
    u32 aramAddr;
    u32 size;
} AramSndFile;

// What each group of the old stack becomes in the new one.
typedef struct StackRemap {
    u16 newSlotPlus1;
    u16 oldIdx;
} StackRemap;

extern OSHeapHandle SoundHeap;
extern DVDFileInfo SoundEffectsDVDFileInfo;
extern s32 NextGameState;
extern s16 KeepCourseDataLoadedMaybe;
extern u32 OpeningStartSfx;
extern s32 MusicVolSetting;
extern s32 SfxVolSetting;
extern u8 MenuMusicTrackIdMaybe;
extern s32 RaceMusicActive;
extern u8* MusicFileDefaultVolumes;
extern s32 LoadFileInProgress;
extern u8 PitCrewVoiceEnabledMaybe;
extern u8 lbl_806906EC[8];
extern s32 lbl_80691284;
extern u8* lbl_80691294;

extern s32 CurSoundStateStackIdx;
extern u32 DgnFilesAramAddr;
extern u32 DgnFilesSize;
extern s32 NumPendingSoundGroupLoads;
extern volatile s32 SoundGroupLoadsInFlight;
extern s32 SoundStackDepth;
extern u8 SoundTestCheatCharacter;
extern u8 SoundTestCheatEnabled;
extern s32 lbl_80691288;
extern u8* lbl_8069128C;
extern u8 lbl_806912F0;
extern char* strchr(const char*, int);
extern s32 rand(void);
void LoadCourseSrmFilesToAram(void);

extern const StateFileEntry SoundStateTable[];
extern const u8 PitCrewFileLetters[];
extern const s32 CourseStateOffsets[];

static SoundStackSlot SoundStackSlots[10];
static SoundStackSlot* SoundStack[10];
static PendingSoundGroup PendingSoundGroups[10];

AramSndFile SoundStateFiles[26] = {
    { "sndinit-state.stk", 0, 0 },
    { "uimusic-state.stk", 0, 0 },
    { "sndtest-state.stk", 0, 0 },
    { "drake-state.stk", 0, 0 },
    { "south-state.stk", 0, 0 },
    { "sinning-state.stk", 0, 0 },
    { "xmech-state.stk", 0, 0 },
    { "venice-state.stk", 0, 0 },
    { "bcb-state.stk", 0, 0 },
    { "sbeach-state.stk", 0, 0 },
    { "dolph-state.stk", 0, 0 },
    { "pitcrewa-state.stk", 0, 0 },
    { "pitcrewb-state.stk", 0, 0 },
    { "pitcrewc-state.stk", 0, 0 },
    { "pitcrewd-state.stk", 0, 0 },
    { "pitcrewe-state.stk", 0, 0 },
    { "pitcrewf-state.stk", 0, 0 },
    { "pitcrewg-state.stk", 0, 0 },
    { "pitcrewh-state.stk", 0, 0 },
    { "pitcrewi-state.stk", 0, 0 },
    { "multipitcrew-state.stk", 0, 0 },
    { "tutorial-state.stk", 0, 0 },
    { "tutorial_eng-state.stk", 0, 0 },
    { NULL, 0, 0 },
    { NULL, 0, 0 },
    { NULL, 0, 0 },
};

void SoundStackAsyncLoadCallback(s32 result, DVDFileInfo* fileInfo);

// TODO: 2 wrong lines: `file` in the last loop is r28 in the original (the register of `offset`), r31 here.
// Declaration orders, a separate local for the loop or for either block, and a static inline that loads, uploads
// and frees a file don't change it. The permuter matches with a copy of `file` passed to OSFreeToHeap (a fakematch).
void LoadSoundBanksToAram(void) {
    u8 buf[0x3F];
    void* file;
    u32* header;
    s32 offset;
    u32 size;
    s32 i;

    if (DgnFilesAramAddr == 0) {
        file = LoadSndFile("dgnfiles.obj", &DgnFilesSize, 1);
        DgnFilesAramAddr = UploadToAram(file, DgnFilesSize);
        OSFreeToHeap(__OSCurrHeap, file);
    }
    if (lbl_806912C0 == NULL) {
        header = (u32*)((u32)&buf[0x1F] & 0xFFFFFFE0);
        offset = FindSndFileOffset("introvoicesEng.dat", NULL);
        if (offset >= 0) {
            SndDVDReadSync(&SoundEffectsDVDFileInfo, header, 0x20, offset);
            size = (*header * 8 + 0x23) & 0xFFFFFFE0;
            lbl_806912C0 = OSAllocFromHeap(SoundHeap, size);
            SndDVDReadSync(&SoundEffectsDVDFileInfo, lbl_806912C0, size, offset);
            for (i = 0; i < lbl_806912C0->count; i++) {
                lbl_806912C0->entries[i].offset += offset;
            }
        }
    }
    for (i = 0; i < 26; i++) {
        if (SoundStateFiles[i].name != NULL && SoundStateFiles[i].aramAddr == 0) {
            file = LoadSndFile(SoundStateFiles[i].name, &SoundStateFiles[i].size, 1);
            SoundStateFiles[i].aramAddr = UploadToAram(file, SoundStateFiles[i].size);
            OSFreeToHeap(__OSCurrHeap, file);
        }
    }
    LoadCourseSrmFilesToAram();
}

// TODO: registers only: the original gives `slot` and then &SoundStack[idx] r30 and `file` r29, ours swaps them.
// Tried every order of the other six declarations, and `local.file` for every `file` (reloads it).
void PushAsyncLoadedSoundGroup(PendingSoundGroup* pending) {
    PendingSoundGroup local;
    SoundGroupFile* file;
    void* pool;
    void* project;
    void* sampDir;
    s32 idx;
    u8* samples;
    s32 slot;

    local = *pending;
    file = local.file;
    idx = local.stackIdx;
    samples = (u8*)file + file->samplesOffset;
    for (slot = 0; slot < 10; slot++) {
        if (SoundStackSlots[slot].pool == NULL) {
            break;
        }
    }
    if (slot >= 10) {
        OSPanic("soundstack.c", 0x1BA, "Error!  sound stack is too large!\n");
    }
    SoundStack[idx] = &SoundStackSlots[slot];
    SoundStack[idx]->groupId = local.entry.groupId;
    strcpy(SoundStack[idx]->name, local.entry.name);
    pool = OSAllocFromHeap(SoundHeap, file->poolSize);
    SoundStack[idx]->pool = pool;
    memcpy(SoundStack[idx]->pool, (u8*)file + file->poolOffset, file->poolSize);
    project = OSAllocFromHeap(SoundHeap, file->projectSize);
    SoundStack[idx]->project = project;
    memcpy(SoundStack[idx]->project, (u8*)file + file->projectOffset, file->projectSize);
    sampDir = OSAllocFromHeap(SoundHeap, file->sampDirSize);
    SoundStack[idx]->sampDir = sampDir;
    memcpy(SoundStack[idx]->sampDir, (u8*)file + file->sampDirOffset, file->sampDirSize);
    SndPushGroup(project, SoundStack[idx]->groupId, samples, sampDir, pool);
    OSFreeToHeap(__OSCurrHeap, local.file);
}

void SoundStackAsyncLoadCallback(s32 result, DVDFileInfo* fileInfo) {
    LoadFileInProgress--;
    if (result != -1) {
        SoundGroupLoadsInFlight--;
    }
}

// TODO: the original reads SoundStateTable, CourseStateOffsets, PitCrewFileLetters, the remap initializer and
// ".obj" from one pooled base (the unit's data isn't split), and keeps `state`, `arg`, `courseId` and
// `needFreeBank` on the stack (frame 0x148, ours 0x138), which moves every stack offset.
void LoadSoundStateStack(u32 state, s32 arg) {
    char name[0x40];
    char lastFile[0x40];
    SoundStackSlot* kept[10];
    StackRemap remap[10] = { 0 };
    StackFile* stack;
    SoundGroupFile* file;
    void* pool;
    void* project;
    void* sampDir;
    void* samples;
    PendingSoundGroup* pending;
    u32 kind;
    s32 courseId;
    s32 needFreeBank;
    s32 async;
    u16 numKept;
    s32 count;
    s32 prio;
    s32 i;
    s32 j;
    s32 slot;

    courseId = -1;
    needFreeBank = 0;
    kind = state;
    numKept = 0;
    async = 0;
    if (kind != 7 || !(arg & 0xFFFF0000)) {
        ResetSoundQueue();
    }
    lbl_80691284 = -1;
    SndVolume(0x7F, 0, 0xFE);
    if (NextGameState == 8 || NextGameState == 2) {
        SndVolume(0, 0, 4);
        SndMasterVolume(0, 0x1F4, 1, 0);
    } else {
        SndVolume(0x7F, 0, 4);
        SndMasterVolume(MusicVolSetting, 0x1F4, 1, 0);
    }
    if ((kind == 7 && (!(arg & 0xFFFF0000) || ((GameKind.kind == 7 || (u16)(GameKind.kind - 4) <= 1) && NextGameState != 9))) ||
        (kind == 6 && NextGameState != 4)) {
        SetActiveVolSettingPtr(&SfxVolSetting);
    } else {
        if (OpeningStartSfx == 0xFFFFFFFF) {
            SndSilence();
        }
        SetActiveVolSettingPtr(&MusicVolSetting);
    }
    if (kind == 7 || (kind == 6 && (arg & 0xFFFF0000))) {
        if (kind == 7) {
            s32 course = (u16)arg;

            courseId = course;
            if (course >= 10) {
                course = 9;
            }
            if (CourseStateOffsets[course] >= 0) {
                kind += CourseStateOffsets[course];
            } else {
                if (NextGameState != 8 && KeepCourseDataLoadedMaybe == 0) {
                    lbl_80691288 = rand();
                    lbl_80691288 &= 7;
                }
                kind += lbl_80691288;
            }
        } else {
            courseId = arg >> 0x11;
        }
    } else if (kind == 4) {
        kind = 3;
    } else if (kind < 4 && kind != 0) {
        kind = 3;
    } else if (kind == 0) {
        memcpy(MusicFileDefaultVolumes, lbl_80691294 + 0xB4, 0x3C);
    }
    while (SoundGroupLoadsInFlight > 0) {
    }
    if (NumPendingSoundGroupLoads > 0) {
        for (i = 0; i < NumPendingSoundGroupLoads; i++) {
            PushAsyncLoadedSoundGroup(&PendingSoundGroups[i]);
        }
    }
    NumPendingSoundGroupLoads = 0;
    if (SoundStateTable[kind].stkName == NULL) {
        return;
    }
    lbl_8069128C = lbl_80691294 + kind * 0x3C;
    if (kind == 0) {
        lbl_8069128C = lbl_80691294 + 0xB4;
    }
    strcpy(name, SoundStateTable[kind].stkName);
    if (state == 1) {
        async = 1;
    }
    if (kind == 6) {
        s32 character = (u16)arg;

        if (character < 0) {
            character = 0;
        } else if (character >= 8) {
            character = 0;
        }
        if (GameKind.numPlayers == 1 && NextGameState != 10 && GameKind.kind != 5) {
            lbl_806912F0 = 0;
            if (GameKind.kind == 7 || GameKind.kind == 4) {
                PitCrewVoiceEnabledMaybe = 0;
            } else {
                PitCrewVoiceEnabledMaybe = 1;
            }
            if (SoundTestCheatCharacter != character) {
                SoundTestCheatEnabled = 0;
            }
            if (SoundTestCheatEnabled == 1) {
                name[7] = 'i';
                character = 8;
            } else {
                name[7] = PitCrewFileLetters[character] + 'a';
            }
            kind = character >= 1 ? character + 15 : character;
        } else {
            PitCrewVoiceEnabledMaybe = 0;
            lbl_806912F0 = 1;
            if (GameKind.kind == 5) {
                strcpy(name, "tutorial_eng-state.stk");
                kind = 0x18;
            } else {
                strcpy(name, "multipitcrew-state.stk");
                kind = 0x17;
            }
            SoundTestCheatEnabled = 0;
        }
        async = 1;
        lbl_8069128C = lbl_80691294 + 0xB4;
    }
    if (kind != CurSoundStateStackIdx) {
        CurSoundStateStackIdx = kind;
        if (state == 7) {
            AssignSfxVolGroups();
        }
        stack = NULL;
        for (i = 0; i < 26; i++) {
            if (SoundStateFiles[i].name != NULL && SoundStateFiles[i].aramAddr != 0 && strcmp(name, SoundStateFiles[i].name) == 0) {
                stack = ReadFromAram(NULL, SoundStateFiles[i].aramAddr, SoundStateFiles[i].size, 1);
                break;
            }
        }
        for (count = 0; count < stack->count; count++) {
            if (strchr(stack->entries[count].name, '.') != NULL) {
                break;
            }
        }
        j = 0;
        for (i = count; i < stack->count; i++) {
            if (stack->entries[i].name[0] != '.' || stack->entries[i].name[1] != '-' || stack->entries[i].name[2] != '1') {
                MusicFileDefaultVolumes[i - count] = lbl_8069128C[j++];
                RegisterMusicTrack(stack->entries[i].name, i - count);
            }
        }
        for (i = 0; i < SoundStackDepth; i++) {
            if (i < count && stack->entries[i].name[0] == '-' && stack->entries[i].name[1] == '1') {
                remap[i].newSlotPlus1 = numKept + 1;
                remap[i].oldIdx = i;
                kept[numKept++] = SoundStack[i];
                SoundStack[i] = NULL;
            } else {
                for (j = 0; j < count; j++) {
                    if (strncmp(SoundStack[i]->name, stack->entries[j].name, 0x13) == 0) {
                        remap[j].newSlotPlus1 = numKept + 1;
                        remap[j].oldIdx = i;
                        kept[numKept++] = SoundStack[i];
                        SoundStack[i] = NULL;
                        break;
                    }
                }
            }
        }
        for (; count > 0; count--) {
            if (stack->entries[count - 1].name[0] != '-' || stack->entries[count - 1].name[1] != '1' || count - 1 == remap[count - 1].oldIdx) {
                break;
            }
        }
        for (i = 0; i < count; i++) {
            if (remap[i].newSlotPlus1 == 0 || i != remap[i].oldIdx) {
                break;
            }
        }
        if (i != SoundStackDepth || SoundStackDepth != count) {
            if (async == 0) {
                SndSilence();
                while (SndIsIdle() == 0) {
                }
            }
            needFreeBank = 1;
        }
        if (SoundStackDepth == 0) {
            needFreeBank = 1;
        }
        if (needFreeBank == 1) {
            FreeSongBank();
        }
        for (j = SoundStackDepth - 1; j >= i; j--) {
            SndPopGroup();
            if (SoundStack[j] != NULL) {
                if (SoundStack[j]->pool != NULL) {
                    OSFreeToHeap(SoundHeap, SoundStack[j]->pool);
                }
                if (SoundStack[j]->project != NULL) {
                    OSFreeToHeap(SoundHeap, SoundStack[j]->project);
                }
                if (SoundStack[j]->sampDir != NULL) {
                    OSFreeToHeap(SoundHeap, SoundStack[j]->sampDir);
                }
                SoundStack[j]->sampDir = NULL;
                SoundStack[j]->project = NULL;
                SoundStack[j]->pool = NULL;
            }
        }
        SoundStackDepth = count;
        for (j = 0; j < i; j++) {
            SoundStack[j] = kept[remap[j].newSlotPlus1 - 1];
        }
        lastFile[0] = 0;
        file = NULL;
        for (; i < SoundStackDepth; i++) {
            strcpy(name, stack->entries[i].name);
            strcat(name, ".obj");
            if (async == 1) {
                prio = i == 0 ? 3 : 2;
                pending = &PendingSoundGroups[SoundGroupLoadsInFlight];
                pending->stackIdx = i;
                memcpy(&pending->entry, &stack->entries[i], sizeof(StackFileEntry));
                LoadFileInProgress++;
                pending->file = LoadSndFileAsync(name, NULL, 1, SoundStackAsyncLoadCallback, prio);
                if (pending->file == NULL) {
                    LoadFileInProgress--;
                    OSPanic("soundstack.c", 0x21B, "failed to allocate memory for sound sample file!!!!\n\n");
                } else {
                    SoundGroupLoadsInFlight++;
                    NumPendingSoundGroupLoads++;
                }
            } else {
                if (strcmp(lastFile, name) != 0) {
                    if (file != NULL) {
                        OSFreeToHeap(__OSCurrHeap, file);
                    }
                    file = LoadSndFile(name, NULL, 1);
                    sampDir = NULL;
                    project = NULL;
                    pool = NULL;
                } else {
                    pool = (u8*)file + file->poolOffset;
                    project = (u8*)file + file->projectOffset;
                    sampDir = (u8*)file + file->sampDirOffset;
                }
                samples = (u8*)file + file->samplesOffset;
                strcpy(lastFile, name);
                if (remap[i].newSlotPlus1 == 0) {
                    for (slot = 0; slot < 10; slot++) {
                        if (SoundStackSlots[slot].pool == NULL) {
                            break;
                        }
                    }
                    SoundStack[i] = &SoundStackSlots[slot];
                    SoundStack[i]->groupId = stack->entries[i].groupId;
                    strcpy(SoundStack[i]->name, stack->entries[i].name);
                    if (pool == NULL) {
                        pool = OSAllocFromHeap(SoundHeap, file->poolSize);
                        SoundStack[i]->pool = pool;
                        memcpy(SoundStack[i]->pool, (u8*)file + file->poolOffset, file->poolSize);
                        project = OSAllocFromHeap(SoundHeap, file->projectSize);
                        SoundStack[i]->project = project;
                        memcpy(SoundStack[i]->project, (u8*)file + file->projectOffset, file->projectSize);
                        sampDir = OSAllocFromHeap(SoundHeap, file->sampDirSize);
                        SoundStack[i]->sampDir = sampDir;
                        memcpy(SoundStack[i]->sampDir, (u8*)file + file->sampDirOffset, file->sampDirSize);
                    } else {
                        SoundStack[i]->sampDir = NULL;
                        SoundStack[i]->project = NULL;
                        SoundStack[i]->pool = NULL;
                    }
                }
                SndPushGroup(project, SoundStack[i]->groupId, samples, sampDir, pool);
            }
        }
        if (async == 0 && file != NULL) {
            OSFreeToHeap(__OSCurrHeap, file);
        }
        if (needFreeBank != 0 && SoundStateTable[kind].songBank != NULL) {
            LoadSongBank(SoundStateTable[kind].songBank);
        }
        if (stack != NULL) {
            OSFreeToHeap(__OSCurrHeap, stack);
        }
    }
    ShuffleMusicTracks(-2);
    if (state == 4) {
        u16 stream = (u32)arg >> 16;

        SndSilence();
        StopSongSeqs();
        FadeOutMusic(0);
        if (stream != 0) {
            PlayMusicStream(0x29, -1, 0, 1);
        } else {
            PlayMusicStream(0x28, -1, 0, 1);
        }
    }
    if (state == 7 && (NextGameState == 9 || GameKind.kind == 7 || (u16)(GameKind.kind - 4) <= 1)) {
        lbl_80691284 = lbl_806906EC[2] + 0x30;
    }
    RaceMusicActive = 0;
    if (state == 7) {
        if (!(arg & 0xFFFF0000)) {
            InitCourseSoundInstances(courseId);
            InitRaceSoundGroups();
        } else if (NextGameState != 14) {
            SetupPitCrewSoundQueue();
        }
    }
    if (state == 6 && (arg & 0xFFFF0000)) {
        InitCourseSoundInstances(courseId);
        InitRaceSoundGroups();
    }
    if (NextGameState == 0) {
        PlayMusicStream(MenuMusicTrackIdMaybe, -1, 0, 1);
    }
    if (NextGameState == 8 || NextGameState == 2) {
        SetActiveVolSettingPtr(&MusicVolSetting);
        if (NextGameState == 8 && (u16)GameKind.kind <= 1) {
            lbl_80691284 = 0x2A;
            return;
        }
        if (state == 7 && (arg & 0xFFFF0000)) {
            PlayMusicStream(0x2A, -1, 0, 1);
        }
    }
}

void SetWeatherSoundParams(u8* params) {
    s32 i;

    for (i = 0; i < 8; i += 2) {
        lbl_806906EC[i] = params[0];
        lbl_806906EC[i + 1] = params[1];
        if (lbl_806906EC[i] >= 3) {
            lbl_806906EC[i] = 2;
        }
        params += 2;
    }
    lbl_806906EC[1] = 0;
}
