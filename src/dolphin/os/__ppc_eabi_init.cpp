#include <dolphin.h>
#include <dolphin/os.h>
#include <dolphin/base/PPCArch.h>

// From pikmin's __ppc_eabi_init.cpp (same OS revision): __init_cpp is static
// here, unlike in the 2001-05 SDK.

#ifdef __cplusplus
extern "C" {
#endif

void __OSPSInit(void);
void __OSCacheInit(void);

typedef void (*voidfunctionptr)(void);
__declspec(section ".ctors") extern voidfunctionptr _ctors[];
__declspec(section ".dtors") extern voidfunctionptr _dtors[];

static void __init_cpp(void);

__declspec(section ".init") asm void __init_hardware(void) {
    nofralloc
    mfmsr  r0
    ori    r0, r0, MSR_FP
    mtmsr  r0
    mflr   r31
    bl     __OSPSInit
    bl     __OSCacheInit
    mtlr   r31
    blr
}

__declspec(section ".init") asm void __flush_cache(void* addr, int size) {
    nofralloc
    lis     r5, 0xffff
    ori     r5, r5, 0xfff1
    and     r5, r5, r3
    subf    r3, r5, r3
    add     r4, r4, r3
loop:
    dcbst   0, r5
    sync
    icbi    0, r5
    addic   r5, r5, 8
    addic.  r4, r4, -8
    bge     loop
    isync
    blr
}

void __init_user(void) {
    __init_cpp();
}

static void __init_cpp(void) {
    voidfunctionptr* constructor;

    // call static initializers
    for (constructor = _ctors; *constructor; constructor++) {
        (*constructor)();
    }
}

static void __fini_cpp(void) {
    voidfunctionptr* destructor;

    // call static finalizers
    for (destructor = _dtors; *destructor; destructor++) {
        (*destructor)();
    }
}

void _ExitProcess(void) {
    PPCHalt();
}

#ifdef __cplusplus
}
#endif
