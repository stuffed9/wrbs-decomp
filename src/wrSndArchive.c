#include <dolphin.h>
#include <string.h>
#include "placeholder.h"
#include <wr/wrMain.h>
#include <wr/wrReset.h>
#include <wr/wrSndArchive.h>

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
            if (size) {
                *size = entry->size;
            }
            return entry->offset;
        }
    }
    if (size) {
        *size = 0;
    }
    return -1;
}

void* LoadSndFile(char* name, u32* outSize, s32 useCurrHeap) {
    u32 size;
    void* buf;
    s32 offset;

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

// The copy of name into n matches the original, where name is copied last in the prologue: parameters are copied
// in order on entry, so the original copied it in the body (docs/matching/regalloc-parameters.md).
// TODO: fakematch, kept to match. The copy has to be a named local numbered just above the parameters (declared
// last): as the inlined FindSndFileOffset's own variable for name (an @ object, as when the inline writes its
// parameter) it comes last too, but buf and offset swap r27 and r28 (7 wrong lines). So no later web of another
// variable can carry it, as in loadBinScene, and no other local of this function has the role of a file name.
void* LoadSndFileAsync(char* name, u32* outSize, s32 useCurrHeap, DVDCallback callback, s32 prio) {
    u32 size;
    void* buf;
    s32 offset;
    char* n; // fakematch

    n = name;
    offset = FindSndFileOffset(n, &size);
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
