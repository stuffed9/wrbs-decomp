#ifndef _METROTRK_TRK_PLATFORM_H
#define _METROTRK_TRK_PLATFORM_H

#include <dolphin/types.h>
#include <stddef.h>

#undef BOOL
#undef FALSE
#undef TRUE

typedef int bool;
#define false 0
#define true 1

#define SECTION_INIT __declspec(section ".init")
#define UNUSED
#define ATTRIBUTE_ALIGN(num) __attribute__((aligned(num)))

#endif
