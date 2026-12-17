#include <version.h>
#include "notify.h"

#include "placeholder.h"

#include "msgbuf.h"
#include "support.h"
#include "targimpl.h"

#if VERSION == VERSION_PAL
DSError TRKDoNotifyStopped(u8 cmdId)
{
    DSError result;
    int sp8;
    MessageBuffer* buffer;
    int spC;

    result = TRKGetFreeBuffer(&spC, &buffer);

    if (result == kNoError) {
        result = TRKAppendBuffer1_ui8(buffer, cmdId);

        if (result == kNoError) {
            if (cmdId == kDSNotifyStopped) {
                TRKTargetAddStopInfo(buffer);
            } else {
                TRKTargetAddExceptionInfo(buffer);
            }
        }

        result = TRKRequestSend(buffer, &sp8, 2, 3, 1);

        if (result == kNoError) {
            TRKReleaseBuffer(sp8);
        }

        TRKReleaseBuffer(spC);
    }

    return result;
}
#else
DSError TRKDoNotifyStopped(u8 cmdId)
{
    DSError result;
#if VERSION != VERSION_PAL
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
#endif
    int reqIdx;
    int bufIdx;
    MessageBuffer* buffer;
#if VERSION != VERSION_PAL
    PAD_STACK(4);
#endif

    result = TRKGetFreeBuffer(&bufIdx, &buffer);

    if (result == kNoError) {
        result = TRKAppendBuffer1_ui8(buffer, cmdId);

        if (result == kNoError) {
            if (cmdId == kDSNotifyStopped) {
                TRKTargetAddStopInfo(buffer);
            } else {
                TRKTargetAddExceptionInfo(buffer);
            }
        }

        result = TRKRequestSend(buffer, &reqIdx, 2, 3, 1);

        if (result == kNoError) {
            TRKReleaseBuffer(reqIdx);
        }

        TRKReleaseBuffer(bufIdx);
    }

    return result;
}
#endif
