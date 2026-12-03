#include "notify.h"

#include "placeholder.h"

#include "msgbuf.h"
#include "support.h"
#include "targimpl.h"

DSError TRKDoNotifyStopped(u8 cmdId)
{
    DSError result;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    int reqIdx;
    int bufIdx;
    MessageBuffer* buffer;
    PAD_STACK(4);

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
