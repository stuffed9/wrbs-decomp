#ifndef _DOLPHIN_OS_OSFASTCAST_H
#define _DOLPHIN_OS_OSFASTCAST_H

// From ac-decomp's include/dolphin/os/OSFastCast.h (only OSInitFastCast so far).

#include "types.h"

// GQR formats
#define OS_GQR_U8 (0x0004)
#define OS_GQR_U16 (0x0005)
#define OS_GQR_S8 (0x0006)
#define OS_GQR_S16 (0x0007)

// GQRs for fast casting
#define OS_FASTCAST_U8 (2)
#define OS_FASTCAST_U16 (3)
#define OS_FASTCAST_S8 (4)
#define OS_FASTCAST_S16 (5)

static inline void OSInitFastCast(void) {
#ifdef __MWERKS__
    asm {
        li r3, OS_GQR_U8
        oris r3, r3, OS_GQR_U8
        mtspr 0x392, r3
        li r3, OS_GQR_U16
        oris r3, r3, OS_GQR_U16
        mtspr 0x393, r3
        li r3, OS_GQR_S8
        oris r3, r3, OS_GQR_S8
        mtspr 0x394, r3
        li r3, OS_GQR_S16
        oris r3, r3, OS_GQR_S16
        mtspr 0x395, r3
    }
#endif
}

#endif // _DOLPHIN_OS_OSFASTCAST_H
