#include "dolphin_trk_glue.h"

#include <dolphin/amc/AmcExi2Comm.h>
#include "targimpl.h"
#include <version.h>

// An older version than pikmin's and melee's: there is no gDBCommTable, so
// every function calls the EXI2 functions of amcstubs directly, and there are
// no read/write buffers (no WriteUARTFlush, WriteUART1 or TRKReadUARTPoll).

asm void TRKLoadContext(register OSContext* ctx, register u32 a)
{
#ifdef __MWERKS__ // clang-format off
    nofralloc
    lwz      r0, OSContext.gpr[0] (ctx)
    lwz      r1, OSContext.gpr[1] (ctx)
    lwz      r2, OSContext.gpr[2] (ctx)
    lhz      r5, OSContext.state (ctx)
    rlwinm.  r6, r5, 0, 30, 30
    beq      lbl_full
    rlwinm   r5, r5, 0, 31, 29
    sth      r5, OSContext.state (ctx)
    lmw      r5, OSContext.gpr[5] (ctx)
    b        lbl_restore
lbl_full:
    lmw      r13, OSContext.gpr[13] (ctx)
lbl_restore:
    mr       r31, ctx
    mr       r3, a
    lwz      r4, OSContext.cr (r31)
    mtcrf    0xff, r4
    lwz      r4, OSContext.lr (r31)
    mtlr     r4
    lwz      r4, OSContext.ctr (r31)
    mtctr    r4
    lwz      r4, OSContext.xer (r31)
    mtxer    r4
    mfmsr    r4
    rlwinm   r4, r4, 0, 17, 15  // clear MSR_EE
    rlwinm   r4, r4, 0, 31, 29  // clear MSR_RI
    mtmsr    r4
    mtsprg   1, r2
    lwz      r4, OSContext.gpr[3] (r31)
    mtsprg   2, r4
    lwz      r4, OSContext.gpr[4] (r31)
    mtsprg   3, r4
    lwz      r2, OSContext.srr0 (r31)
    lwz      r4, OSContext.srr1 (r31)
    lwz      r31, OSContext.gpr[31] (r31)
    b        TRKInterruptHandler
#endif // clang-format on
}

#if VERSION == VERSION_PAL
// The later MetroTRK (melee's dolphin_trk_glue.c): the functions go through a comm table, for
// the NDEV's debugger interface or the EXI2 port of amcstubs.
int Hu_IsStub(void);
int AMC_IsStub(void);
int DBInitComm(void*, void*);
int DBInitInterrupts(void);
int DBQueryData(void);
int DBRead(void*, u32);
int DBWrite(const void*, u32);
int DBOpen(void);
int DBClose(void);

static DBCommTable gDBCommTable = { NULL, NULL, NULL, NULL, NULL, NULL, NULL };
#endif

void TRKEXICallBack(__OSInterrupt interrupt, OSContext* ctx)
{
    OSEnableScheduler();
    TRKLoadContext(ctx, 0x500);
}

#if VERSION == VERSION_PAL
int InitMetroTRKCommTable(int hwId)
{
    BOOL isStub;

    if (hwId == HARDWARE_NDEV) {
        isStub = Hu_IsStub();
        gDBCommTable.initialize_func = (DBCommInitFunc)DBInitComm;
        gDBCommTable.initinterrupts_func = (DBCommFunc)DBInitInterrupts;
        gDBCommTable.peek_func = (DBCommFunc)DBQueryData;
        gDBCommTable.read_func = (DBCommReadFunc)DBRead;
        gDBCommTable.write_func = (DBCommWriteFunc)DBWrite;
        gDBCommTable.open_func = (DBCommFunc)DBOpen;
        gDBCommTable.close_func = (DBCommFunc)DBClose;
        return isStub;
    } else {
        isStub = AMC_IsStub();
        gDBCommTable.initialize_func = (DBCommInitFunc)EXI2_Init;
        gDBCommTable.initinterrupts_func = (DBCommFunc)EXI2_EnableInterrupts;
        gDBCommTable.peek_func = (DBCommFunc)EXI2_Poll;
        gDBCommTable.read_func = (DBCommReadFunc)EXI2_ReadN;
        gDBCommTable.write_func = (DBCommWriteFunc)EXI2_WriteN;
        gDBCommTable.open_func = (DBCommFunc)EXI2_Reserve;
        gDBCommTable.close_func = (DBCommFunc)EXI2_Unreserve;
        return isStub;
    }
}

void TRKUARTInterruptHandler(void)
{
}

DSError TRKInitializeIntDrivenUART(u32 baudRate, u32 flags, u32 unused, void* pendingInput)
{
    gDBCommTable.initialize_func(pendingInput, TRKEXICallBack);
    return kNoError;
}

void EnableEXI2Interrupts(void)
{
    gDBCommTable.initinterrupts_func();
}

int TRKPollUART(void)
{
    return gDBCommTable.peek_func();
}

DSError TRK_ReadUARTN(void* bytes, u32 length)
{
    int readErr = gDBCommTable.read_func(bytes, length);
    return !readErr ? kNoError : kUARTError;
}

DSError TRK_WriteUARTN(const void* bytes, u32 length)
{
    int writeErr = gDBCommTable.write_func(bytes, length);
    return !writeErr ? kNoError : kUARTError;
}

void ReserveEXI2Port(void)
{
    gDBCommTable.open_func();
}

void UnreserveEXI2Port(void)
{
    gDBCommTable.close_func();
}
#else

void TRKUARTInterruptHandler(void)
{
}

DSError TRKInitializeIntDrivenUART(u32 baudRate, u32 flags, u32 unused, void* pendingInput)
{
    EXI2_Init(pendingInput, (EXICallback)TRKEXICallBack);
    return kNoError;
}

void EnableEXI2Interrupts(void)
{
    EXI2_EnableInterrupts();
}

int TRKPollUART(void)
{
    return EXI2_Poll();
}

DSError TRK_ReadUARTN(void* bytes, u32 length)
{
    int readErr = EXI2_ReadN(bytes, length);
    return readErr == 0 ? 0 : -1;
}

DSError TRK_WriteUARTN(const void* bytes, u32 length)
{
    int writeErr = EXI2_WriteN(bytes, length);
    return writeErr == 0 ? 0 : -1;
}

void ReserveEXI2Port(void)
{
    EXI2_Reserve();
}

void UnreserveEXI2Port(void)
{
    EXI2_Unreserve();
}
#endif

void TRK_board_display(char* str)
{
    OSReport(str);
}
