#include <dolphin.h>
#include <string.h>
#include "placeholder.h"

// The sound data archive, sound/snddata.obj: every sound file is read from it by name.
// The file name is a guess.

typedef struct SndArchiveHeader {
    u32 unk0;
    u32 unk4;
    u32 numFiles; // 0x8
    u8 unkC[0x20 - 0xC];
} SndArchiveHeader;

// Table of contents entry
typedef struct SndArchiveEntry {
    char name[0x20]; // 0x0
    u32 offset;      // 0x20
    u32 size;        // 0x24
    u8 unk28[0x40 - 0x28];
} SndArchiveEntry;

extern OSHeapHandle SoundHeap;

void CheckResetRequest(s32);
void HandleDiscError(void);
void CloseSndDataArchive(void);

static char SndDataArchivePath[0x20];
DVDFileInfo SoundEffectsDVDFileInfo;

static u32 SndDataArchiveIsOpen;
static s32 SndDVDReadPending;
static SndArchiveHeader* SndDataArchiveHeader;
static SndArchiveEntry* SndDataArchiveToc;

void SndDVDReadCallback(s32 result, DVDFileInfo* fileInfo) {
    SndDVDReadPending--;
}

void SndDVDReadSync(DVDFileInfo* fileInfo, void* addr, s32 length, s32 offset) {
    SndDVDReadPending = 1;
    DVDReadAsync(fileInfo, addr, length, offset, SndDVDReadCallback);
    while (SndDVDReadPending > 0) {
        CheckResetRequest(1);
        HandleDiscError();
    }
}

void OpenSndDataArchive(char* path) {
    CloseSndDataArchive();
    strcpy(SndDataArchivePath, path);
    if (!DVDOpen(SndDataArchivePath, &SoundEffectsDVDFileInfo)) {
        SndDataArchiveIsOpen = FALSE;
        return;
    }
    SndDataArchiveIsOpen = TRUE;
    SndDataArchiveHeader = OSAllocFromHeap(SoundHeap, sizeof(SndArchiveHeader));
    SndDVDReadSync(&SoundEffectsDVDFileInfo, SndDataArchiveHeader, sizeof(SndArchiveHeader), 0);
    SndDataArchiveToc = OSAllocFromHeap(SoundHeap, SndDataArchiveHeader->numFiles * sizeof(SndArchiveEntry));
    SndDVDReadSync(&SoundEffectsDVDFileInfo, SndDataArchiveToc, SndDataArchiveHeader->numFiles * sizeof(SndArchiveEntry),
                   sizeof(SndArchiveHeader));
}

void CloseSndDataArchive(void) {
    if (SndDataArchiveIsOpen) {
        DVDClose(&SoundEffectsDVDFileInfo);
        if (SndDataArchiveHeader != NULL) {
            OSFreeToHeap(SoundHeap, SndDataArchiveHeader);
            SndDataArchiveHeader = NULL;
        }
        if (SndDataArchiveToc != NULL) {
            OSFreeToHeap(SoundHeap, SndDataArchiveToc);
            SndDataArchiveToc = NULL;
        }
    }
    SndDataArchiveIsOpen = FALSE;
}

s32 FindSndFileOffset(char* name, u32* size) {
    SndArchiveEntry* entry;
    PAD_STACK(8);

    if (!SndDataArchiveIsOpen) {
        return -1;
    }
    for (entry = SndDataArchiveToc; entry < SndDataArchiveToc + SndDataArchiveHeader->numFiles; entry++) {
        if (strcmp(entry->name, name) == 0) {
            if (size != NULL) {
                *size = entry->size;
            }
            return entry->offset;
        }
    }
    if (size != NULL) {
        *size = 0;
    }
    return -1;
}

// TODO: the original inlines FindSndFileOffset without its two size != NULL checks, but still keeps size on the stack;
// no compiler version or flag folds the checks, and an inline without them puts size in a register.
// FindSndFileOffset's unexplained PAD_STACK(8) may be part of the same story.
void* LoadSndFile(char* name, u32* outSize, s32 useCurrHeap) {
    u32 size;
    s32 offset;
    void* buf;

    offset = FindSndFileOffset(name, &size);
    if (offset < 0) {
        return NULL;
    }
    if (!useCurrHeap) {
        buf = OSAllocFromHeap(SoundHeap, size);
    } else {
        buf = OSAllocFromHeap(__OSCurrHeap, size);
    }
    if (buf == NULL) {
        if (outSize != NULL) {
            *outSize = 0;
        }
        return NULL;
    }
    SndDVDReadSync(&SoundEffectsDVDFileInfo, buf, size, offset);
    if (outSize != NULL) {
        *outSize = size;
    }
    return buf;
}

// TODO: the same as LoadSndFile
void* LoadSndFileAsync(char* name, u32* outSize, s32 useCurrHeap, DVDCallback callback, s32 prio) {
    u32 size;
    s32 offset;
    void* buf;

    offset = FindSndFileOffset(name, &size);
    if (offset < 0) {
        return NULL;
    }
    if (!useCurrHeap) {
        buf = OSAllocFromHeap(SoundHeap, size);
    } else {
        buf = OSAllocFromHeap(__OSCurrHeap, size);
    }
    if (buf == NULL) {
        if (outSize != NULL) {
            *outSize = 0;
        }
        return NULL;
    }
    DVDReadAsyncPrio(&SoundEffectsDVDFileInfo, buf, size, offset, callback, prio);
    if (outSize != NULL) {
        *outSize = size;
    }
    return buf;
}
