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

// TODO: only the copy of name is scheduled first in the prologue, where the original has it last (2 wrong lines,
// 0 with registers masked). A junk `char* n = name;` passed to FindSndFileOffset matches, but only declared
// after the other locals (declared first: 14); the same junk local leaves LoadSndFile matching. So the original
// copies name at the inline site, like an inliner temp (refs/mwcc CInline.c setup_inline_locals_and_arguments),
// but MWCC makes one only when the inline body writes the parameter or takes its address, or the argument has
// side effects, and FindSndFileOffset does neither. Declaration orders, rewrite_search, assignment in the if,
// an initialized declaration and `if (outSize)` don't give it. 1080's version (8002F2E0) takes an extra
// DVDFileInfo* first, so it doesn't settle it. The body as a static inline called by LoadSndFileAsync, with the
// same parameters or with the DVDFileInfo* first like 1080's, is far off (104 lines).
// Codegen emits the parameter copies in order in the entry block, so the original's late copy is a body
// assignment into a variable made after the locals. The inliner makes an argument temp only for a written or
// address-taken parameter, or an argument that is an address-taken local. No change: mwcc_whatif (no reversal
// closer), `const char*` in FindSndFileOffset, `char name[]`, `register`, a `(char*)` cast; the copy as a local
// of FindSndFileOffset: 7 or 15. The junk copy works because name's own copy then merges into r3 and the copy
// into n, a body statement, comes after the entry copies; in LoadSndFile each copy waits for its stw, which hides
// the order. Other compilers (GC/1.0, 1.1) don't change it. Same cause as loadBinScene and LeanRiderPoseBySlipMaybe
// (docs/matching/regalloc-parameters.md).
void* LoadSndFileAsync(char* name, u32* outSize, s32 useCurrHeap, DVDCallback callback, s32 prio) {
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
    DVDReadAsyncPrio(&SoundEffectsDVDFileInfo, buf, size, offset, callback, prio);
    if (outSize != NULL) {
        *outSize = size;
    }
    return buf;
}
