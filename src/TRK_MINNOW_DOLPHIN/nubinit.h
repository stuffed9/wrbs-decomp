#ifndef _METROTRK_NUBINIT_H
#define _METROTRK_NUBINIT_H

#include "trk_platform.h"

#include "dserror.h"

DSError TRKInitializeNub(void);
DSError TRKTerminateNub(void);
void TRKNubWelcome(void);
bool TRKInitializeEndian(void);

extern bool gTRKBigEndian;

#endif
