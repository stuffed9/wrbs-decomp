#ifndef _METROTRK_MEMMAP_H
#define _METROTRK_MEMMAP_H

#include "trk_platform.h"

typedef struct memRange {
    u8* start; // 0x00
    u8* end; // 0x04
    bool readable; // 0x08
    bool writeable; // 0x0C
} memRange; // size = 0x10

const memRange gTRKMemMap[] = { { (u8*) 0x00000000, (u8*) 0xFFFFFFFF, true,
                                  true } };

#endif
