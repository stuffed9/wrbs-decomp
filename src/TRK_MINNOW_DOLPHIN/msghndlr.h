#ifndef _METROTRK_MSGHNDLR_H
#define _METROTRK_MSGHNDLR_H

#include "trk_platform.h"

#include "dserror.h"
#include "msgbuf.h"
#include "msgcmd.h"

typedef struct msgbuf_t {
    u32 msgLength; // 0x00
    // TODO: fix enum size shenanigans
    /* 0x04 */ union msgbuf_t_x4 {
        u8 commandId;
        MessageCommandID commandIdInt;
    } x4;
    /* 0x08 */ union msgbuf_t_x8 {
        u8 replyError;
        DSReplyError replyErrorInt;
    } x8;
    u32 unk0C; // 0x0C
    u8 unk10[0x30]; // 0x10
} msgbuf_t; // size = 0x40

void TRKMessageIntoReply(MessageBuffer*, MessageCommandID, DSReplyError);
DSError TRKDoUnsupported(MessageBuffer*);
DSError TRKDoCPUType(MessageBuffer*);
DSError TRKDoFlushCache(MessageBuffer*);
bool GetTRKConnected(void);
DSError TRKDoConnect(MessageBuffer* buf);
DSError TRKDoDisconnect(MessageBuffer* buf);
DSError TRKDoReset(MessageBuffer* buf);
DSError TRKDoOverride(MessageBuffer* buf);
DSError TRKDoVersions(MessageBuffer* buf);
DSError TRKDoSupportMask(MessageBuffer* buf);
DSError TRKDoReadMemory(MessageBuffer* buf);
DSError TRKDoWriteMemory(MessageBuffer* buf);
DSError TRKDoReadRegisters(MessageBuffer* buf);
DSError TRKDoWriteRegisters(MessageBuffer* buf);
DSError TRKDoContinue(MessageBuffer* buf);
DSError TRKDoStep(MessageBuffer* buf);
DSError TRKDoStop(MessageBuffer* buf);
DSError TRKDoSetOption(MessageBuffer* buf);
DSError TRKStandardACK(MessageBuffer* b, MessageCommandID commandId,
                       DSReplyError replyError);

#endif
