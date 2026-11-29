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
    void* data;            // 0x0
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
extern volatile s32 NumPendingSoundGroupLoads;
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

// The stack file of each sound state.
const StateFileEntry SoundStateTable[26] = {
    { "sndinit-state.stk", NULL },
    { "uimusic-state.stk", NULL },
    { "uimusic-state.stk", NULL },
    { "uimusic-state.stk", NULL },
    { "uimusic-state.stk", NULL },
    { "sndtest-state.stk", NULL },
    { "pitcrewa-state.stk", NULL },
    { "drake-state.stk", NULL },
    { "south-state.stk", NULL },
    { "sinning-state.stk", NULL },
    { "xmech-state.stk", NULL },
    { "venice-state.stk", NULL },
    { "bcb-state.stk", NULL },
    { "sbeach-state.stk", NULL },
    { "dolph-state.stk", NULL },
    { "pitcrewb-state.stk", NULL },
    { "pitcrewc-state.stk", NULL },
    { "pitcrewd-state.stk", NULL },
    { "pitcrewe-state.stk", NULL },
    { "pitcrewf-state.stk", NULL },
    { "pitcrewg-state.stk", NULL },
    { "pitcrewh-state.stk", NULL },
    { "pitcrewi-state.stk", NULL },
    { "multipitcrew-state.stk", NULL },
    { "tutorial-state.stk", NULL },
    { "tutorial_eng-state.stk", NULL },
};

// The letter of each character's pit crew file, as an offset from 'a'.
const u8 PitCrewFileLetters[9] = { 3, 4, 1, 2, 6, 0, 7, 5, 8 };

// What each course adds to the race state, or -1 for a random variant.
const s32 CourseStateOffsets[10] = { 7, 6, 5, 3, 0, -1, 4, 1, 2, 0 };

void SoundStackAsyncLoadCallback(s32 result, DVDFileInfo* fileInfo);

void LoadSoundBanksToAram(void) {
    u8 buf[0x3F];
    u32* header;
    void* dgnFile;
    s32 offset;
    void* file;
    u32 size;
    s32 i;
    s32 j;

    if (DgnFilesAramAddr == 0) {
        dgnFile = LoadSndFile("dgnfiles.obj", &DgnFilesSize, 1);
        DgnFilesAramAddr = UploadToAram(dgnFile, DgnFilesSize);
        OSFreeToHeap(__OSCurrHeap, dgnFile);
    }
    if (lbl_806912C0 == NULL) {
        header = (u32*)((u32)&buf[0x1F] & 0xFFFFFFE0);
        offset = FindSndFileOffset("introvoicesEng.dat", NULL);
        if (offset >= 0) {
            SndDVDReadSync(&SoundEffectsDVDFileInfo, header, 0x20, offset);
            size = (*header * 8 + 0x23) & 0xFFFFFFE0;
            lbl_806912C0 = OSAllocFromHeap(SoundHeap, size);
            SndDVDReadSync(&SoundEffectsDVDFileInfo, lbl_806912C0, size, offset);
            for (j = 0; j < lbl_806912C0->count; j++) {
                lbl_806912C0->entries[j].offset += offset;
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

void PushAsyncLoadedSoundGroup(PendingSoundGroup* pending) {
    PendingSoundGroup local;
    u8* data;
    SoundGroupFile* file;
    void* pool;
    void* project;
    void* sampDir;
    s32 idx;
    u8* samples;
    s32 slot;

    local = *pending;
    data = (u8*)local.data;
    file = (SoundGroupFile*)data;
    idx = local.stackIdx;
    samples = data + file->samplesOffset;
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
    pool = SoundStack[idx]->pool = OSAllocFromHeap(SoundHeap, file->poolSize);
    memcpy(SoundStack[idx]->pool, data + file->poolOffset, file->poolSize);
    project = SoundStack[idx]->project = OSAllocFromHeap(SoundHeap, file->projectSize);
    memcpy(SoundStack[idx]->project, data + file->projectOffset, file->projectSize);
    sampDir = SoundStack[idx]->sampDir = OSAllocFromHeap(SoundHeap, file->sampDirSize);
    memcpy(SoundStack[idx]->sampDir, data + file->sampDirOffset, file->sampDirSize);
    SndPushGroup(project, SoundStack[idx]->groupId, samples, sampDir, pool);
    OSFreeToHeap(__OSCurrHeap, local.data);
}

void SoundStackAsyncLoadCallback(s32 result, DVDFileInfo* fileInfo) {
    LoadFileInProgress--;
    if (result != -1) {
        SoundGroupLoadsInFlight--;
    }
}

// fabricated
static inline StackFile* ReadStackFile(char* name) {
    s32 i;

    for (i = 0; i < 26; i++) {
        if (SoundStateFiles[i].name != NULL && SoundStateFiles[i].aramAddr != 0 && strcmp(name, SoundStateFiles[i].name) == 0) {
            return ReadFromAram(NULL, SoundStateFiles[i].aramAddr, SoundStateFiles[i].size, 1);
        }
    }
    return NULL;
}

// fabricated: the name and parameters. A global function inlined into LoadSoundStateStack and stripped by the
// linker: its OSPanic message comes before LoadSoundStateStack's "Files.obj" in .data.
void LoadSoundGroupAsync(char* name, StackFileEntry* entry, s32 idx) {
    s32 prio = idx == 0 ? 3 : 2;
    PendingSoundGroup* pending = &PendingSoundGroups[SoundGroupLoadsInFlight];

    pending->stackIdx = idx;
    memcpy(&pending->entry, entry, sizeof(StackFileEntry));
    LoadFileInProgress++;
    pending->data = LoadSndFileAsync(name, NULL, 1, SoundStackAsyncLoadCallback, prio);
    if (pending->data == NULL) {
        LoadFileInProgress--;
        OSPanic("soundstack.c", 0x21B, "failed to allocate memory for sound sample file!!!!\n\n");
    } else {
        SoundGroupLoadsInFlight++;
        NumPendingSoundGroupLoads++;
    }
}

// TODO: registers only (11 masked wrong lines): in the last loop, the original's two pointers to `stack->entries[group]`
// serve the two strcpy and then the memcpy and `.groupId`, where ours shares one between the strcpy and the memcpy, and
// the remap pointer takes another register. Tried `stack->entries + group`, passing `stack` to LoadSoundGroupAsync,
// its parameter orders, and the async code written in the loop; also every spelling of the name, entry and
// groupId addresses (`(stack->entries + group)->`, `&...name[0]`, `entry->name` in the memcpy), a static inline,
// and rewrite_search. In the original the memcpy's entry address is not shared with the name's, as if CSE missed it.
void LoadSoundStateStack(u32 kind, s32 arg) {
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
    s32 courseId;
    s32 needFreeBank;
    u32 state;
    s32 async;
    u16 numKept;
    s32 count;
    s32 i;
    s32 j;
    s32 slot;
    s32 track;
    s32 group;

    PAD_STACK(12);

    state = kind;
    numKept = 0;
    async = 0;
    courseId = -1;
    needFreeBank = 0;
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
            s32 course = arg & 0xFFFF;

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
        s32 character = arg & 0xFFFF;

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
        stack = ReadStackFile(name);
        for (count = 0; count < stack->count; count++) {
            if (strchr(stack->entries[count].name, '.') != NULL) {
                break;
            }
        }
        j = 0;
        for (i = count; i < stack->count; i++) {
            track = i - count;
            if (stack->entries[i].name[0] != '.' || stack->entries[i].name[1] != '-' || stack->entries[i].name[2] != '1') {
                MusicFileDefaultVolumes[track] = lbl_8069128C[j];
                j++;
                RegisterMusicTrack(stack->entries[i].name, track);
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
        for (group = i; group < SoundStackDepth; group++) {
            strcpy(name, stack->entries[group].name);
            strcat(name, "Files.obj");
            if (async == 1) {
                LoadSoundGroupAsync(name, &stack->entries[group], group);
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
                if (remap[group].newSlotPlus1 == 0) {
                    for (slot = 0; slot < 10; slot++) {
                        if (SoundStackSlots[slot].pool == NULL) {
                            break;
                        }
                    }
                    SoundStack[group] = &SoundStackSlots[slot];
                    SoundStack[group]->groupId = stack->entries[group].groupId;
                    strcpy(SoundStack[group]->name, stack->entries[group].name);
                    if (pool == NULL) {
                        pool = SoundStack[group]->pool = OSAllocFromHeap(SoundHeap, file->poolSize);
                        memcpy(SoundStack[group]->pool, (u8*)file + file->poolOffset, file->poolSize);
                        project = SoundStack[group]->project = OSAllocFromHeap(SoundHeap, file->projectSize);
                        memcpy(SoundStack[group]->project, (u8*)file + file->projectOffset, file->projectSize);
                        sampDir = SoundStack[group]->sampDir = OSAllocFromHeap(SoundHeap, file->sampDirSize);
                        memcpy(SoundStack[group]->sampDir, (u8*)file + file->sampDirOffset, file->sampDirSize);
                    } else {
                        SoundStack[group]->sampDir = NULL;
                        SoundStack[group]->project = NULL;
                        SoundStack[group]->pool = NULL;
                    }
                }
                SndPushGroup(project, SoundStack[group]->groupId, samples, sampDir, pool);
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
        s32 stream = (u32)arg >> 16;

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
