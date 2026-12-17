#include <version.h>
#include "dispatch.h"

#include "placeholder.h"

#include "msghndlr.h"

u32 gTRKDispatchTableSize;

typedef DSError (*DispatchCallback)(MessageBuffer* buf);

DispatchCallback gTRKDispatchTable[] = {
    TRKDoUnsupported,
    TRKDoConnect,
    TRKDoDisconnect,
    TRKDoReset,
    TRKDoVersions,
    TRKDoSupportMask,
    TRKDoCPUType,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoReadMemory,
    TRKDoWriteMemory,
    TRKDoReadRegisters,
    TRKDoWriteRegisters,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoFlushCache,
    TRKDoUnsupported,
    TRKDoContinue,
    TRKDoStep,
    TRKDoStop,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    TRKDoUnsupported,
    NULL,
    NULL,
};

DSError TRKInitializeDispatcher(void)
{
    gTRKDispatchTableSize = 32; // ARRAY_COUNT(gTRKDispatchTable) - 2;
    return kNoError;
}

DSError TRKDispatchMessage(MessageBuffer* buffer)
{
    DSError result = kDispatchError;
#if VERSION != VERSION_PAL
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
#endif
    u8 command;
#if VERSION != VERSION_PAL
    PAD_STACK(4);
#endif

    TRKSetBufferPosition(buffer, 0);
    TRKReadBuffer1_ui8(buffer, &command);

    if (command < gTRKDispatchTableSize) {
        result = gTRKDispatchTable[command](buffer);
    }

    return result;
}
