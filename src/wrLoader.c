#include <dolphin.h>
#include <string.h>
#include <wr/wrLoader.h>

// Background file loader: a thread that reads (and decompresses) the files queued by LoaderAddFile.
// Only the queueing functions are left: LoaderInit, LoaderUpdate and LoaderDoneCallBack were stripped.

#define LOADER_QUEUE_SIZE 32

typedef struct LoaderRequest {
    char name[0x40];
    void* buf;        // 0x40: *bufPtr when queued
    u32 bufSize;      // 0x44: *sizePtr when queued, 0 without sizePtr
    void** bufPtr;    // 0x48
    u32* sizePtr;     // 0x4C
    u32 arg3;         // 0x50
    s32 status;       // 0x54
} LoaderRequest;

typedef struct LoaderRequestQueue {
    s32 writeIdx;
    s32 readIdx;
    LoaderRequest requests[LOADER_QUEUE_SIZE];
} LoaderRequestQueue;

// Only used by the stripped functions (probably the thread and its stack); the real objects are unknown.
static u8 lbl_80661440[0x5360] ATTRIBUTE_ALIGN(32);
static LoaderRequestQueue LoaderQueue;

// Globals are laid out in reverse declaration order (statics are not).
u8 LoaderThreadSuspended;
OSThread* LoaderThread;

// The stripped functions' strings are still in .data, in order; the linker strips these dummies.
static void StrippedLoaderInit(void) {
    OSReport(__FILE__);
    OSReport("LoaderInit: error, cannot start the thread\n");
}

void LoaderAddFile(char* name, void** bufPtr, u32* sizePtr, u32 arg3) {
    LoaderRequest* req;

    if (LoaderThread == NULL) {
        OSPanic(__FILE__, 133, "LoaderAddFile: error, the loader thread is not created!!!\n");
    }
    if (name == NULL || strlen(name) >= 63 || bufPtr == NULL) {
        OSPanic(__FILE__, 137, "LoaderAddFile: error, invalid parameters\n");
    }
    if (LoaderQueue.writeIdx == ((LoaderQueue.readIdx - 1) & (LOADER_QUEUE_SIZE - 1))) {
        OSSuspendThread(LoaderThread);
        LoaderThreadSuspended = TRUE;
    }

    req = &LoaderQueue.requests[LoaderQueue.writeIdx];
    strcpy(req->name, name);
    req->bufPtr = bufPtr;
    req->sizePtr = sizePtr;
    req->buf = *bufPtr;
    req->bufSize = sizePtr ? *sizePtr : 0;
    req->arg3 = arg3;
    req->status = 0;
    LoaderQueue.writeIdx = (LoaderQueue.writeIdx + 1) & (LOADER_QUEUE_SIZE - 1);
}

static void StrippedLoaderUpdate(void) {
    OSReport("LoaderUpdate: error, %s cannot be opened\n");
    OSReport("LoaderUpdate: error, fail to read from %s\n");
    OSReport("LoaderUpdate: error, %s does not contain compressed data\n");
    OSReport("LoaderUpdate: error, cannot allocate %d bytes for %s\n");
    OSReport("LoaderUpdate: error, buffer is not big enough to decompress %s (%d < %d)\n");
}

static void StrippedLoaderDoneCallBack(void) {
    OSReport("LoaderDoneCallBack: error, read failure");
}

BOOL LoaderIsQueueEmpty(void) {
    if (LoaderQueue.readIdx == LoaderQueue.writeIdx) {
        return TRUE;
    }
    return FALSE;
}
