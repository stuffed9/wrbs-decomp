#include <dolphin.h>
#include <musyx.h>
#include <string.h>
#include "placeholder.h"

// The song bank: MusyX songs whose sample banks are copied to ARAM.
// No state stack in this build has a song bank, so LoadSongBank is never called.
// The file name is a guess.
// TODO: this TU starts somewhere from PlaySfx to AllocUnusedSoundBuffers: only the .bss pool base of the song bank
// functions shows that they are a separate TU from InitSound.

#define SOUND_ARAM_BASE 0x868000

// Header of the .obj files of MusyX data in the sound archive: four sections (pool, project, sample directory, samples)
typedef struct SndObjSection {
    u32 unk0;   // 0x0
    u32 offset; // 0x4: from the start of the file
    u32 size;   // 0x8
    u8 unkC[0x28 - 0xC];
} SndObjSection;

typedef struct SndObjHeader {
    SndObjSection pool; // 0x0
    SndObjSection proj; // 0x28
    SndObjSection sdir; // 0x50
    SndObjSection samp; // 0x78
} SndObjHeader;

// The song bank's song list, in its pool data
typedef struct SongEntry {
    u8 unk0[0x20];
    u16 group;    // 0x20
    u16 unk22;    // 0x22: offset by the group's entry in groupoffsets.dat
    u32 aramAddr; // 0x24
} SongEntry;

typedef struct SongList {
    u32 count;
    SongEntry entries[1];
} SongList;

typedef struct SongTrackEntry {
    u32 unk0;
    void* data; // 0x4
} SongTrackEntry;

typedef struct SongTrackList {
    u32 unk0;
    u32 unk4;
    u32 count;               // 0x8
    SongTrackEntry* entries; // 0xC
} SongTrackList;

typedef struct SongTrackTable {
    u32 count;
    SongTrackList lists[1];
} SongTrackTable;

typedef struct SongBankState {
    void* unusedBuffers[3]; // 0x0: allocated, never used
    s32 unkC;               // 0xC
    SND_SEQID seq0;         // 0x10
    SND_SEQID seq1;         // 0x14
    SND_SEQID seq2;         // 0x18
    s32 unk1C;              // 0x1C
    s32 flags;              // 0x20
    s32 unk24;              // 0x24
    s32 unk28;              // 0x28
    s32 unk2C;              // 0x2C
    u32* banks;             // 0x30: the number of sample banks, then their offsets
    u32* bankSizes;         // 0x34
    u8* data;               // 0x38: NULL when no bank is loaded
    SongList* songs;        // 0x3C
    SongTrackTable* tracks; // 0x40
    s32 loading;            // 0x44
} SongBankState;

extern OSHeapHandle SoundHeap;
extern s32 MusicVolSetting;
extern u32* GroupOffsets;

void* LoadSndFile(char* name, u32* outSize, s32 useCurrHeap);
void FreeSongBank(void);

static SongBankState SongBank;

void AllocUnusedSoundBuffers(void) {
    s32 i;

    for (i = 0; i < 3; i++) {
        if (SongBank.unusedBuffers[i] == NULL) {
            SongBank.unusedBuffers[i] = OSAllocFromHeap(SoundHeap, 0x5000);
        }
    }
}

void LoadSongBank(char* name) {
    u32 projSize;
    SndObjHeader* file;
    u32 i;
    u32 j;
    u32* banks;
    PAD_STACK(0x40);

    SongBank.loading = 1;
    if (SongBank.data != NULL) {
        FreeSongBank();
    }
    file = LoadSndFile(name, NULL, 1);
    if (file == NULL) {
        return;
    }

    SongBank.data = OSAllocFromHeap(SoundHeap, file->pool.size);
    memcpy(SongBank.data, (u8*)file + file->pool.offset, file->pool.size);
    SongBank.songs = (SongList*)SongBank.data;
    SongBank.tracks = (SongTrackTable*)(SongBank.data + SongBank.songs->count * sizeof(SongEntry) + 4);

    // The project section holds the sample banks: copy them to ARAM and keep only their offsets
    projSize = file->proj.size;
    SongBank.banks = (u32*)((u8*)file + file->proj.offset);
    SongBank.bankSizes = OSAllocFromHeap(SoundHeap, SongBank.banks[0] * 4);
    for (i = 0; i < SongBank.banks[0] - 1; i++) {
        SongBank.bankSizes[i] = SongBank.banks[i + 2] - SongBank.banks[i + 1];
    }
    SongBank.bankSizes[i] = projSize - SongBank.banks[i + 1];
    while (ARGetDMAStatus()) {}
    DCStoreRange((u8*)SongBank.banks + SongBank.banks[1], projSize - SongBank.banks[1]);
    ARStartDMA(ARAM_DIR_MRAM_TO_ARAM, (u32)SongBank.banks + SongBank.banks[1], SOUND_ARAM_BASE,
               projSize - SongBank.banks[1]);
    banks = OSAllocFromHeap(SoundHeap, SongBank.banks[1]);
    memcpy(banks, SongBank.banks, SongBank.banks[1]);
    OSFreeToHeap(__OSCurrHeap, file);
    SongBank.banks = banks;

    for (i = 0; i < SongBank.songs->count; i++) {
        SongBank.songs->entries[i].aramAddr = SongBank.banks[i + 1] - SongBank.banks[1] + SOUND_ARAM_BASE;
        SongBank.songs->entries[i].unk22 += GroupOffsets[SongBank.songs->entries[i].group];
    }
    for (i = 0; i < SongBank.tracks->count; i++) {
        SongTrackList* list = &SongBank.tracks->lists[i];

        list->entries = (SongTrackEntry*)(SongBank.data + (u32)list->entries);
        for (j = 0; j < list->count; j++) {
            SongTrackEntry* entry = &list->entries[j];

            entry->data = SongBank.data + (u32)entry->data;
        }
    }

    SongBank.flags = 0;
    SongBank.seq0 = SongBank.seq1 = SongBank.unk24 = -1;
    SongBank.unk1C = SongBank.seq2 = -1;
    SongBank.unkC = 0;
    while (ARGetDMAStatus()) {}
}

void MuteMasterVolume(void) {
    SndMasterVolume(0, 0, 1, 0);
}

void RestoreMasterVolume(void) {
    SndMasterVolume(MusicVolSetting, 0, 1, 0);
}

void StopSongSeqs(void) {
    if (SndSeqGetValid(SongBank.seq0)) {
        SndSeqStop(SongBank.seq0);
    }
    if (SndSeqGetValid(SongBank.seq1)) {
        SndSeqStop(SongBank.seq1);
    }
    if (SndSeqGetValid(SongBank.seq2)) {
        SndSeqStop(SongBank.seq2);
    }
    SongBank.seq0 = SongBank.seq1 = SongBank.unk24 = -1;
    SongBank.seq2 = SongBank.unk1C = -1;
    SongBank.flags = 0;
    SongBank.unkC = 0;
}

BOOL IsSongSeqActiveMaybe(void) {
    return (SongBank.flags & 5) != 0;
}

void FreeSongBank(void) {
    if (SongBank.data != NULL) {
        OSFreeToHeap(SoundHeap, SongBank.bankSizes);
        OSFreeToHeap(SoundHeap, SongBank.banks);
        OSFreeToHeap(SoundHeap, SongBank.data);
        SongBank.bankSizes = NULL;
        SongBank.data = NULL;
        SongBank.songs = NULL;
        SongBank.tracks = NULL;
    }
}

