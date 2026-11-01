#include <dolphin/exi.h>
#include <dolphin/os.h>

// From pikmin's src/exi/EXIUart.c (same SDK revision), with its macros
// resolved for OS_BUILD_VERSION 20010719.

static u32 serEnabled = 0;

u32 InitializeUART(u32 baudRate) {
    if (!(OSGetConsoleType() & 0x10000000)) {
        serEnabled = 0;
        return 2;
    }

    serEnabled = 0xA5FF005A;
    return 0;
}

u32 ReadUARTN(void* bytes, u32 length) {
    return 4;
}

static int QueueLength(void) {
    u32 cmd;

    if (!EXISelect(0, 1, 3))
        return -1;

    cmd = 0x20010000;
    EXIImm(0, &cmd, 4, 1, NULL);
    EXISync(0);

    EXIImm(0, &cmd, 1, 0, NULL);
    EXISync(0);
    EXIDeselect(0);

    return 16 - (int)((cmd >> 24) & 0xff);
}

u32 WriteUARTN(void* buf, u32 len) {
    u32 cmd;
    int qLen;
    s32 xLen;
    char* ptr;
    BOOL locked;
    u32 error;

    if (serEnabled != 0xA5FF005A)
        return 2;

    locked = EXILock(0, 1, 0);
    if (!locked) {
        return 0;
    }

    for (ptr = (char*)buf; ptr - (char*)buf < len; ptr++) {
        if (*ptr == '\n')
            *ptr = '\r';
    }

    error = 0;
    cmd = 0xA0010000;
    while (len) {
        qLen = QueueLength();
        if (qLen < 0) {
            error = -1;
            break;
        }

        if (qLen < 12 && qLen < len)
            continue;

        if (!EXISelect(0, 1, 3)) {
            error = -1;
            break;
        }

        EXIImm(0, &cmd, 4, 1, NULL);
        EXISync(0);

        while (qLen && len) {
            if (qLen < 4 && qLen < len)
                break;
            xLen = (len < 4) ? (s32)len : 4;
            EXIImm(0, buf, xLen, 1, NULL);
            (char*)buf += xLen;
            len -= xLen;
            qLen -= xLen;
            EXISync(0);
        }
        EXIDeselect(0);
    }

    EXIUnlock(0);
    return error;
}
