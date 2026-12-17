#include <version.h>
#include "serpoll.h"

#include "placeholder.h"

#include "dolphin_trk_glue.h"
#include "msgbuf.h"
#include "msghndlr.h"
#include "nubevent.h"

void* gTRKInputPendingPtr;
static FramingState gTRKFramingState;

#if VERSION == VERSION_PAL
MessageBufferID TRKTestForPacket(void)
{
    int bytes;
    int batch;
    DSError err;
    MessageBuffer* b;
    int id;

    bytes = TRKPollUART();

    if (bytes > 0) {
        TRKGetFreeBuffer(&id, &b);
        if (bytes > 0x880) {
            for (; bytes > 0; bytes -= batch) {
                batch = bytes > 0x880 ? 0x880 : bytes;
                TRK_ReadUARTN(b->fData, batch);
            }
            TRKStandardACK(b, kDSReplyNAK, 6);
        } else {
            err = TRK_ReadUARTN(b->fData, bytes);
            if (err == kNoError) {
                b->fLength = bytes;
                return id;
            }
        }
    }

    if (id != -1) {
        TRKReleaseBuffer(id);
    }
    return -1;
}
#else
MessageBufferID TRKTestForPacket(void)
{
    int bytes;
    int batch;
    DSError err;
#if VERSION != VERSION_PAL
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
#endif
    int id;
    MessageBuffer* b;

    bytes = TRKPollUART();

    if (bytes > 0) {
        TRKGetFreeBuffer(&id, &b);
        if (bytes > 0x880) {
            for (; bytes > 0; bytes -= batch) {
                batch = bytes > 0x880 ? 0x880 : bytes;
                TRK_ReadUARTN(b->fData, batch);
            }
            TRKStandardACK(b, kDSReplyNAK, 6);
        } else {
            err = TRK_ReadUARTN(b->fData, bytes);
            if (err == kNoError) {
                b->fLength = bytes;
                return id;
            }
        }
    }

    if (id != -1) {
        TRKReleaseBuffer(id);
    }
    return -1;
}
#endif
void TRKGetInput(void)
{
    MessageBuffer* msgbuffer;
    MessageBufferID bufID;
    u8 command;

    bufID = TRKTestForPacket();

    if (bufID != -1) {
        msgbuffer = TRKGetBuffer(bufID);
        TRKSetBufferPosition(msgbuffer, 0);
        TRKReadBuffer1_ui8(msgbuffer, &command);
        if (command < 0x80) {
            TRKProcessInput(bufID);
        } else {
            TRKReleaseBuffer(bufID);
        }
    }
}

void TRKProcessInput(MessageBufferID bufID)
{
    NubEvent event;

    TRKConstructEvent(&event, 2);
    event.fMessageBufferID = bufID;
    gTRKFramingState.fBufferID = -1;
    TRKPostEvent(&event);
}

DSError TRKInitializeSerialHandler(void)
{
    gTRKFramingState.fBufferID = -1;
    gTRKFramingState.fReceiveState = 0;
    gTRKFramingState.fEscape = 0;
    return kNoError;
}

DSError TRKTerminateSerialHandler(void)
{
    return kNoError;
}
