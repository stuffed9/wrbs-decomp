#include <dolphin.h>
#include <dolphin/os.h>
#include <dolphin/dvd.h>

#include "__os.h"
#include <version.h>

// Not in the 2001-05 SDK: from pikmin's OSReboot.c (same OS revision), with
// its macros resolved for OS_BUILD_VERSION 20010719.

void __OSDoHotReset(s32 code);
void __DVDPrepareResetAsync(DVDCBCallback callback);
BOOL DVDCheckDisk(void);

typedef void (*voidfunctionptr)(void);

u32 OS_UNK_CODE : 0x817FFFF8;
u32 OS_HOT_RESET_CODE : 0x817FFFFC;
volatile u8 OS_REBOOT_BOOL : 0x800030E2;
#if VERSION >= VERSION_DEMO
void *OS_BOOT_REGION_START : 0x812FDFF0;
void *OS_BOOT_REGION_END : 0x812FDFEC;
#endif

typedef struct ApploaderHeader {
    char date[16];  // 0x0
    u32 entry;      // 0x10
    u32 size;       // 0x14
    u32 rebootSize; // 0x18
    u32 reserved2;  // 0x1C
} ApploaderHeader;

#if VERSION >= VERSION_DEMO
static void *SaveStart = NULL;
static void *SaveEnd = NULL;
#endif

static volatile BOOL Prepared = FALSE;

static ApploaderHeader Header ATTRIBUTE_ALIGN(32);

static asm void Run(register voidfunctionptr entrypoint) {
    fralloc
    bl     OSDisableInterrupts
    bl     ICFlashInvalidate
    sync
    isync
    mtlr   entrypoint
    blr
    frfree
    blr
}

static void ReadApploader(DVDCommandBlock* dvdCmd, void* addr, u32 offset, u32 numBytes) {
    while (Prepared == FALSE) {
    }
    DVDReadAbsAsyncForBS(dvdCmd, addr, numBytes, offset + 0x2440, NULL);

    while (TRUE) {
        switch (dvdCmd->state) {
        case 0:
            break;
        case 1:
        default:
            continue;
        case -1:
        case 2:
        case 3:
        case 4:
        case 5:
        case 6:
        case 7:
        case 8:
        case 9:
        case 10:
        case 11:
            __OSDoHotReset(OS_HOT_RESET_CODE);
            continue;
        }
        break;
    }
}

static void Callback(s32 result, DVDCommandBlock* block) {
    Prepared = TRUE;
}

void __OSReboot(u32 resetCode, u32 bootDol) {
    OSContext exceptionContext;
    DVDCommandBlock dvdCmd;
    DVDCommandBlock dvdCmd2;
    u32 numBytes;
    u32 offset;

    OSDisableInterrupts();

    OS_HOT_RESET_CODE = resetCode;
    OS_UNK_CODE = 0;
    OS_REBOOT_BOOL = TRUE;
#if VERSION >= VERSION_DEMO
    OS_BOOT_REGION_START = SaveStart;
    OS_BOOT_REGION_END = SaveEnd;
#endif
    OSClearContext(&exceptionContext);
    OSSetCurrentContext(&exceptionContext);
    DVDInit();
#if VERSION >= VERSION_DEMO
    DVDSetAutoInvalidation(TRUE);
#endif

    __DVDPrepareResetAsync(Callback);

    if (!DVDCheckDisk()) {
        __OSDoHotReset(OS_HOT_RESET_CODE);
    }

    __OSMaskInterrupts(0xFFFFFFE0);
    __OSUnmaskInterrupts(0x400);

    OSEnableInterrupts();

    offset = 0;
    numBytes = 32;
    ReadApploader(&dvdCmd, (void*)&Header, offset, numBytes);

    offset = Header.size + 0x20;
    numBytes = OSRoundUp32B(Header.rebootSize);
    ReadApploader(&dvdCmd2, (void*)0x81300000, offset, numBytes);

    ICInvalidateRange((void*)0x81300000, numBytes);
    Run((voidfunctionptr)0x81300000);
}
