#include <dolphin.h>
#include <dolphin/ar.h>
#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct STREAM_BUFFER {
    struct STREAM_BUFFER* next;
    u32 aram;
    u32 length;
    u32 allocLength;
} STREAM_BUFFER;

static ARQRequest AramQueue[16];
static STREAM_BUFFER AramStreamBuffers[64];

static u32 AramTop;
static u32 AramWrite;
static u32 AramStream;
static volatile u8 AramQueueWrite;
static volatile u8 AramQueueValid;
static STREAM_BUFFER* AramUsedStreamBuffers;
static STREAM_BUFFER* AramFreeStreamBuffers;
static STREAM_BUFFER* AramIdleStreamBuffers;

void InitStreamBuffers(void);

void AramQueueCallback(u32 ptr) {
    --AramQueueValid;
}

void AramUploadData(void* mram, u32 aram, u32 len, u32 highPrio) {
    int old;

    while (AramQueueValid >= 16) {
    }
    old = OSDisableInterrupts();
    AramQueue[AramQueueWrite].owner = 42;
    AramQueue[AramQueueWrite].type = 0;
    AramQueue[AramQueueWrite].priority = highPrio != 0 ? 1 : 0;
    AramQueue[AramQueueWrite].source = (u32)mram;
    AramQueue[AramQueueWrite].dest = aram;
    AramQueue[AramQueueWrite].length = len;
    AramQueue[AramQueueWrite].callback = AramQueueCallback;
    ARQPostRequest(&AramQueue[AramQueueWrite], AramQueue[AramQueueWrite].owner, AramQueue[AramQueueWrite].type,
                   AramQueue[AramQueueWrite].priority, AramQueue[AramQueueWrite].source,
                   AramQueue[AramQueueWrite].dest, AramQueue[AramQueueWrite].length,
                   AramQueue[AramQueueWrite].callback);
    ++AramQueueValid;
    AramQueueWrite = (AramQueueWrite + 1) % 16;
    OSRestoreInterrupts(old);
}

void AramSyncTransferQueue(void) {
    while (AramQueueValid != 0) {
    }
}

void AramInit(u32 length) {
    s16* tmpMem;
    u32 i;
    u32 aramBase;

    MUSY_ASSERT_MSG(length > sizeof(s16) * 640, "ARAM size is too small");
    aramBase = ARGetBaseAddress();
    tmpMem = (s16*)salMalloc(sizeof(s16) * 640);
    MUSY_ASSERT_MSG(tmpMem != NULL, "Could not allocate temporary storage");
    for (i = 0; i < 640; ++i) {
        tmpMem[i] = 0;
    }
    DCFlushRange(tmpMem, sizeof(s16) * 640);
    AramQueueValid = 0;
    AramQueueWrite = 0;
    AramUploadData(tmpMem, aramBase, sizeof(s16) * 640, 0);
    AramSyncTransferQueue();
    salFree(tmpMem);
    AramTop = aramBase + length;
    if (AramTop > ARGetSize()) {
        AramTop = ARGetSize();
    }
    AramWrite = aramBase + sizeof(s16) * 640;
    InitStreamBuffers();
    MUSY_DEBUG("MusyX ARAM handler initialized\n");
}

void AramExit(void) {
}

u32 AramGetZeroBuffer(void) {
    return ARGetBaseAddress();
}

void* AramStoreData(void* src, u32 len) {
    u32 addr;

    len = (len + 31) & ~31;
    MUSY_ASSERT_MSG(AramWrite + len <= AramStream, "Data will not fit in remaining ARAM space");
    MUSY_DEBUG("Uploading %d bytes to ARAM from %08x to %08x...\n", len, src, AramWrite);
    MUSY_ASSERT_MSG(((u32)src & 31) == 0, "MRAM address is not aligned properly");
    DCFlushRange(src, len);
    AramUploadData(src, AramWrite, len, 0);
    addr = AramWrite;
    AramWrite += len;
    return (void*)addr;
}

void AramRemoveData(void* aram, u32 len) {
    len = (len + 31) & ~31;
    AramWrite -= len;
    MUSY_ASSERT_MSG((u32)aram == AramWrite, "Current ARAM address does not match originally allocated one");
}

void InitStreamBuffers(void) {
    u32 i;

    AramUsedStreamBuffers = NULL;
    AramFreeStreamBuffers = NULL;
    AramIdleStreamBuffers = AramStreamBuffers;
    for (i = 1; i < 64; ++i) {
        AramStreamBuffers[i - 1].next = &AramStreamBuffers[i];
    }
    AramStreamBuffers[i - 1].next = NULL;
    AramStream = AramTop;
}

u8 AramAllocateStreamBuffer(u32 len) {
    STREAM_BUFFER* sb;
    STREAM_BUFFER* oSb;
    STREAM_BUFFER* lastSb;
    u32 minLen;

    len = (len + 31) & ~31;
    lastSb = oSb = NULL;
    minLen = -1;
    for (sb = AramFreeStreamBuffers; sb != NULL; sb = sb->next) {
        if (sb->allocLength == len) {
            oSb = sb;
            break;
        }
        if (sb->allocLength > len && minLen > sb->allocLength) {
            oSb = sb;
            minLen = sb->allocLength;
        }
        lastSb = sb;
    }
    if (oSb == NULL) {
        if (AramIdleStreamBuffers != NULL && AramStream - len >= AramWrite) {
            oSb = AramIdleStreamBuffers;
            AramIdleStreamBuffers = oSb->next;
            oSb->allocLength = len;
            oSb->length = len;
            AramStream -= len;
            oSb->aram = AramStream;
            oSb->next = AramUsedStreamBuffers;
            AramUsedStreamBuffers = oSb;
        }
    } else {
        if (lastSb != NULL) {
            lastSb->next = oSb->next;
        } else {
            AramFreeStreamBuffers = oSb->next;
        }
        oSb->length = len;
        oSb->next = AramUsedStreamBuffers;
        AramUsedStreamBuffers = oSb;
    }
    if (oSb == NULL) {
        MUSY_DEBUG("No stream buffer slots available or ARAM.\n\n");
        return 0xFF;
    }
    return oSb - AramStreamBuffers;
}

u32 AramGetStreamBufferAddress(u8 id, u32* len) {
    MUSY_ASSERT_MSG(id != 0xFF, "Stream buffer ID is invalid");
    if (len != NULL) {
        *len = AramStreamBuffers[id].length;
    }
    return AramStreamBuffers[id].aram;
}

void AramFreeStreamBuffer(u8 id) {
    STREAM_BUFFER* fSb;
    STREAM_BUFFER* sb;
    STREAM_BUFFER* lastSb;
    STREAM_BUFFER* nextSb;
    u32 minAddr;

    MUSY_ASSERT_MSG(id != 0xFF, "Stream buffer ID is invalid");
    fSb = &AramStreamBuffers[id];
    lastSb = NULL;
    sb = AramUsedStreamBuffers;
    while (sb != NULL) {
        if (sb == fSb) {
            if (lastSb != NULL) {
                lastSb->next = fSb->next;
            } else {
                AramUsedStreamBuffers = fSb->next;
            }
            break;
        } else {
            lastSb = sb;
            sb = sb->next;
        }
    }
    if (fSb->aram == AramStream) {
        fSb->next = AramIdleStreamBuffers;
        AramIdleStreamBuffers = fSb;
        minAddr = -1;
        sb = AramUsedStreamBuffers;
        while (sb != NULL) {
            if (sb->aram <= minAddr) {
                minAddr = sb->aram;
            }
            sb = sb->next;
        }
        sb = AramFreeStreamBuffers;
        while (sb != NULL) {
            nextSb = sb->next;
            if (sb->aram < minAddr) {
                AramFreeStreamBuffers = sb->next;
                sb->next = AramIdleStreamBuffers;
                AramIdleStreamBuffers = sb;
            }
            sb = nextSb;
        }
        AramStream = minAddr != -1 ? minAddr : AramTop;
        return;
    }
    fSb->next = AramFreeStreamBuffers;
    AramFreeStreamBuffers = fSb;
}

#ifdef __cplusplus
}
#endif
