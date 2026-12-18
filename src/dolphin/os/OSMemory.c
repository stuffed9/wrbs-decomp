#include <dolphin.h>
#include <dolphin/os.h>
#include <dolphin/hw_regs.h>
#include <placeholder.h>

#include "__os.h"

// Only PAL's later SDK and the demo's SDK have this file: from pikmin's OSMemory.c with its macros
// resolved for OS_BUILD_VERSION 20011112, the Nov 12 2001 SDK of PAL.
// The demo's version is earlier: no error table, no OSProtectRange, no BAT setup for 24 and 48 MB.

#define TRUNC(n, a) (((u32)(n)) & ~((a) - 1))

static BOOL OnReset(BOOL final);

static OSResetFunctionInfo ResetFunctionInfo = {
    OnReset,
    127,
};

#if VERSION == VERSION_PAL
u32 OSGetPhysicalMemSize(void)
{
    return *(u32 *)OSPhysicalToCached(0x0028);
}

u32 OSGetConsoleSimulatedMemSize(void)
{
    return *(u32 *)OSPhysicalToCached(0x00F0);
}
#endif

static BOOL OnReset(BOOL final)
{
    if (final != FALSE) {
        __MEMRegs[8] = 0xFF;
        __OSMaskInterrupts(0xF0000000);
    }
    return TRUE;
}

static void MEMIntrruptHandler(__OSInterrupt interrupt, OSContext *context)
{
    u32 addr;
    u32 cause;

    cause = __MEMRegs[15];
    addr = (((u32)__MEMRegs[18] & 0x3FF) << 16) | __MEMRegs[17];
    __MEMRegs[16] = 0;

#if VERSION == VERSION_PAL
    if (__OSErrorTable[__OS_EXCEPTION_MEMORY_PROTECTION]) {
        __OSErrorTable[__OS_EXCEPTION_MEMORY_PROTECTION](__OS_EXCEPTION_MEMORY_PROTECTION, context, cause, addr);
        return;
    }
#endif

    __OSUnhandledException(__OS_EXCEPTION_MEMORY_PROTECTION, context, cause, addr);
}

#if VERSION == VERSION_PAL

void OSProtectRange(u32 chan, void *addr, u32 nBytes, u32 control)
{
    BOOL enabled;
    u32 start;
    u32 end;
    u16 reg;

    if (4 <= chan) {
        return;
    }

    control &= 3;

    end = (u32)addr + nBytes;
    start = TRUNC(addr, 1u << 10);
    end = ROUND(end, 1u << 10);

    DCFlushRange((void *)start, end - start);

    enabled = OSDisableInterrupts();

    __OSMaskInterrupts(0x80000000 >> chan);

    __MEMRegs[0 + 2 * chan] = (u16)(start >> 10);
    __MEMRegs[1 + 2 * chan] = (u16)(end >> 10);

    reg = __MEMRegs[8];
    reg &= ~(3 << 2 * chan);
    reg |= control << 2 * chan;
    __MEMRegs[8] = reg;

    if (control != 3) {
        __OSUnmaskInterrupts(0x80000000 >> chan);
    }

    OSRestoreInterrupts(enabled);
}

static asm void Config24MB(void)
{
    nofralloc

    li       r7,     0x00000000

    lis      r4,     0x00000002 @ha
    addi     r4, r4, 0x00000002 @l
    lis      r3,     0x800001ff @ha
    addi     r3, r3, 0x800001ff @l

    lis      r6,     0x01000002 @ha
    addi     r6, r6, 0x01000002 @l
    lis      r5,     0x810000ff @ha
    addi     r5, r5, 0x810000ff @l

    isync

    mtdbatu  0, r7
    mtdbatl  0, r4
    mtdbatu  0, r3
    isync

    mtibatu  0, r7
    mtibatl  0, r4
    mtibatu  0, r3
    isync

    mtdbatu  2, r7
    mtdbatl  2, r6
    mtdbatu  2, r5
    isync

    mtibatu  2, r7
    mtibatl  2, r6
    mtibatu  2, r5
    isync

    mfmsr    r3
    ori      r3, r3, MSR_IR | MSR_DR
    mtsrr1   r3

    mflr     r3
    mtsrr0   r3
    rfi
}

static asm void Config48MB(void)
{
    nofralloc

    li       r7,     0x00000000

    lis      r4,     0x00000002 @ha
    addi     r4, r4, 0x00000002 @l
    lis      r3,     0x800003ff @ha
    addi     r3, r3, 0x800003ff @l

    lis      r6,     0x02000002 @ha
    addi     r6, r6, 0x02000002 @l
    lis      r5,     0x820001ff @ha
    addi     r5, r5, 0x820001ff @l

    isync

    mtdbatu  0, r7
    mtdbatl  0, r4
    mtdbatu  0, r3
    isync

    mtibatu  0, r7
    mtibatl  0, r4
    mtibatu  0, r3
    isync

    mtdbatu  2, r7
    mtdbatl  2, r6
    mtdbatu  2, r5
    isync

    mtibatu  2, r7
    mtibatl  2, r6
    mtibatu  2, r5
    isync

    mfmsr    r3
    ori      r3, r3, MSR_IR | MSR_DR
    mtsrr1   r3

    mflr     r3
    mtsrr0   r3
    rfi
}

static asm void RealMode(register u32 addr)
{
    nofralloc
    clrlwi  addr, addr, 2
    mtsrr0  addr
    mfmsr   r3
    rlwinm  r3, r3, 0, 28, 25
    mtsrr1  r3
    rfi
}
#endif

void __OSInitMemoryProtection(void)
{
    u32 simulatedSize;
#if VERSION == VERSION_PAL
    BOOL enabled;
#endif
    PAD_STACK(32);

#if VERSION == VERSION_PAL
    simulatedSize = OSGetConsoleSimulatedMemSize();
    enabled = OSDisableInterrupts();
    if (simulatedSize <= 0x1800000) {
        RealMode((u32)&Config24MB);
    } else if (simulatedSize <= 0x3000000) {
        RealMode((u32)&Config48MB);
    }
#endif

    __MEMRegs[16] = 0;
    __MEMRegs[8] = 0xFF;

    __OSMaskInterrupts(0xF0000000);
    __OSSetInterruptHandler(__OS_INTERRUPT_MEM_0, MEMIntrruptHandler);
    __OSSetInterruptHandler(__OS_INTERRUPT_MEM_1, MEMIntrruptHandler);
    __OSSetInterruptHandler(__OS_INTERRUPT_MEM_2, MEMIntrruptHandler);
    __OSSetInterruptHandler(__OS_INTERRUPT_MEM_3, MEMIntrruptHandler);
    __OSSetInterruptHandler(__OS_INTERRUPT_MEM_ADDRESS, MEMIntrruptHandler);
    OSRegisterResetFunction(&ResetFunctionInfo);

#if VERSION == VERSION_PAL
    if (OSGetConsoleSimulatedMemSize() < OSGetPhysicalMemSize() && OSGetConsoleSimulatedMemSize() == 0x1800000) {
#else
    simulatedSize = __OSSimulatedMemSize;
    if (simulatedSize < __OSPhysicalMemSize && simulatedSize == 0x1800000) {
#endif
        __MEMRegs[20] = 2;
    }

    __OSUnmaskInterrupts(OS_INTERRUPTMASK_MEM_ADDRESS);

#if VERSION == VERSION_PAL
    OSRestoreInterrupts(enabled);
#endif
}
