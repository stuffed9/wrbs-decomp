#ifndef _METROTRK_SERPOLL_H
#define _METROTRK_SERPOLL_H

#include "trk_platform.h"

#include "msgbuf.h"

typedef unsigned char FCSType;

typedef enum ReceiverState {
    kWaitFlag = 0,
    kFoundFlag = 1,
    kInFrame = 2,
    kFrameOverflow = 3
} ReceiverState;

typedef struct FramingState {
    MessageBufferID fBufferID; // 0x00
    MessageBuffer* fBuffer; // 0x04
    u8 fReceiveState; // 0x08
    int fEscape; // 0x0C
    FCSType fFCS; // 0x10
} FramingState; // size = 0x11

void TRKGetInput(void);
void TRKProcessInput(int);
DSError TRKInitializeSerialHandler(void);
DSError TRKTerminateSerialHandler(void);
MessageBufferID TRKTestForPacket(void);

extern void* gTRKInputPendingPtr;

#endif
