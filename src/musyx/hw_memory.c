#include <musyx.h>

// Defined in hardware.c.
extern SND_HOOKS salHooks;

void* salMalloc(u32 size) {
    return salHooks.malloc(size);
}

void salFree(void* addr) {
    salHooks.free(addr);
}
