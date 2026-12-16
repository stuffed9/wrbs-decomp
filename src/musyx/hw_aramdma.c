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

static ARQRequest aramQueue[16];
static STREAM_BUFFER aramStreamBuffers[64];

static u32 aramTop;
static u32 aramWrite;
static u32 aramStream;
static volatile u8 aramQueueWrite;
static volatile u8 aramQueueValid;
static STREAM_BUFFER* aramUsedStreamBuffers;
static STREAM_BUFFER* aramFreeStreamBuffers;
static STREAM_BUFFER* aramIdleStreamBuffers;

void InitStreamBuffers(void);

void aramQueueCallback(u32 ptr) {
    --aramQueueValid;
}

void aramUploadData(void* mram, u32 aram, u32 len, u32 highPrio) {
    int old;

    while (aramQueueValid >= 16) {
    }
    old = OSDisableInterrupts();
    aramQueue[aramQueueWrite].owner = 42;
    aramQueue[aramQueueWrite].type = 0;
    aramQueue[aramQueueWrite].priority = highPrio != 0 ? 1 : 0;
    aramQueue[aramQueueWrite].source = (u32)mram;
    aramQueue[aramQueueWrite].dest = aram;
    aramQueue[aramQueueWrite].length = len;
    aramQueue[aramQueueWrite].callback = aramQueueCallback;
    ARQPostRequest(&aramQueue[aramQueueWrite], aramQueue[aramQueueWrite].owner, aramQueue[aramQueueWrite].type,
                   aramQueue[aramQueueWrite].priority, aramQueue[aramQueueWrite].source,
                   aramQueue[aramQueueWrite].dest, aramQueue[aramQueueWrite].length,
                   aramQueue[aramQueueWrite].callback);
    ++aramQueueValid;
    aramQueueWrite = (aramQueueWrite + 1) % 16;
    OSRestoreInterrupts(old);
}

void aramSyncTransferQueue(void) {
    while (aramQueueValid != 0) {
    }
}

void aramInit(u32 length) {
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
    aramQueueValid = 0;
    aramQueueWrite = 0;
    aramUploadData(tmpMem, aramBase, sizeof(s16) * 640, 0);
    aramSyncTransferQueue();
    salFree(tmpMem);
    aramTop = aramBase + length;
    if (aramTop > ARGetSize()) {
        aramTop = ARGetSize();
    }
    aramWrite = aramBase + sizeof(s16) * 640;
    InitStreamBuffers();
    MUSY_DEBUG("MusyX ARAM handler initialized\n");
}

void aramExit(void) {
}

u32 aramGetZeroBuffer(void) {
    return ARGetBaseAddress();
}

void* aramStoreData(void* src, u32 len) {
    u32 addr;

    len = (len + 31) & ~31;
    MUSY_ASSERT_MSG(aramWrite + len <= aramStream, "Data will not fit in remaining ARAM space");
    MUSY_DEBUG("Uploading %d bytes to ARAM from %08x to %08x...\n", len, src, aramWrite);
    MUSY_ASSERT_MSG(((u32)src & 31) == 0, "MRAM address is not aligned properly");
    DCFlushRange(src, len);
    aramUploadData(src, aramWrite, len, 0);
    addr = aramWrite;
    aramWrite += len;
    return (void*)addr;
}

void aramRemoveData(void* aram, u32 len) {
    len = (len + 31) & ~31;
    aramWrite -= len;
    MUSY_ASSERT_MSG((u32)aram == aramWrite, "Current ARAM address does not match originally allocated one");
}

void InitStreamBuffers(void) {
    u32 i;

    aramUsedStreamBuffers = NULL;
    aramFreeStreamBuffers = NULL;
    aramIdleStreamBuffers = aramStreamBuffers;
    for (i = 1; i < 64; ++i) {
        aramStreamBuffers[i - 1].next = &aramStreamBuffers[i];
    }
    aramStreamBuffers[i - 1].next = NULL;
    aramStream = aramTop;
}

u8 aramAllocateStreamBuffer(u32 len) {
    STREAM_BUFFER* sb;
    STREAM_BUFFER* oSb;
    STREAM_BUFFER* lastSb;
    u32 minLen;

    len = (len + 31) & ~31;
    lastSb = oSb = NULL;
    minLen = -1;
    for (sb = aramFreeStreamBuffers; sb != NULL; sb = sb->next) {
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
        if (aramIdleStreamBuffers != NULL && aramStream - len >= aramWrite) {
            oSb = aramIdleStreamBuffers;
            aramIdleStreamBuffers = oSb->next;
            oSb->allocLength = len;
            oSb->length = len;
            aramStream -= len;
            oSb->aram = aramStream;
            oSb->next = aramUsedStreamBuffers;
            aramUsedStreamBuffers = oSb;
        }
    } else {
        if (lastSb != NULL) {
            lastSb->next = oSb->next;
        } else {
            aramFreeStreamBuffers = oSb->next;
        }
        oSb->length = len;
        oSb->next = aramUsedStreamBuffers;
        aramUsedStreamBuffers = oSb;
    }
    if (oSb == NULL) {
        MUSY_DEBUG("No stream buffer slots available or ARAM.\n\n");
        return 0xFF;
    }
    return oSb - aramStreamBuffers;
}

u32 aramGetStreamBufferAddress(u8 id, u32* len) {
    MUSY_ASSERT_MSG(id != 0xFF, "Stream buffer ID is invalid");
    if (len != NULL) {
        *len = aramStreamBuffers[id].length;
    }
    return aramStreamBuffers[id].aram;
}

void aramFreeStreamBuffer(u8 id) {
    STREAM_BUFFER* fSb;
    STREAM_BUFFER* sb;
    STREAM_BUFFER* lastSb;
    STREAM_BUFFER* nextSb;
    u32 minAddr;

    MUSY_ASSERT_MSG(id != 0xFF, "Stream buffer ID is invalid");
    fSb = &aramStreamBuffers[id];
    lastSb = NULL;
    sb = aramUsedStreamBuffers;
    while (sb != NULL) {
        if (sb == fSb) {
            if (lastSb != NULL) {
                lastSb->next = fSb->next;
            } else {
                aramUsedStreamBuffers = fSb->next;
            }
            break;
        } else {
            lastSb = sb;
            sb = sb->next;
        }
    }
    if (fSb->aram == aramStream) {
        fSb->next = aramIdleStreamBuffers;
        aramIdleStreamBuffers = fSb;
        minAddr = -1;
        sb = aramUsedStreamBuffers;
        while (sb != NULL) {
            if (sb->aram <= minAddr) {
                minAddr = sb->aram;
            }
            sb = sb->next;
        }
        sb = aramFreeStreamBuffers;
        while (sb != NULL) {
            nextSb = sb->next;
            if (sb->aram < minAddr) {
                aramFreeStreamBuffers = sb->next;
                sb->next = aramIdleStreamBuffers;
                aramIdleStreamBuffers = sb;
            }
            sb = nextSb;
        }
        aramStream = minAddr != -1 ? minAddr : aramTop;
        return;
    }
    fSb->next = aramFreeStreamBuffers;
    aramFreeStreamBuffers = fSb;
}

#ifdef __cplusplus
}
#endif
