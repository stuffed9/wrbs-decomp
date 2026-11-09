#ifndef _METROTRK_MEM_TRK_H
#define _METROTRK_MEM_TRK_H

#include "trk_platform.h"

SECTION_INIT void* TRK_memcpy(void* dst, const void* src, size_t n);
SECTION_INIT void* TRK_memset(void* dst, int val, size_t n);
void TRK_fill_mem(void* dest, int val, size_t count);

#endif
