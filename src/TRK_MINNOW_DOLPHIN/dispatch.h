#ifndef _METROTRK_DISPATCH_H
#define _METROTRK_DISPATCH_H

#include "dserror.h"
#include "msgbuf.h"

DSError TRKInitializeDispatcher(void);
DSError TRKDispatchMessage(MessageBuffer* buf);

#endif
