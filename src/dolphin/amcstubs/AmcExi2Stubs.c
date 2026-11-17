#include <dolphin/amc/AmcExi2Comm.h>

// From refs/dolsdk2001/src/amcstubs/AmcExi2Stubs.c.
// This build has no AMC_IsStub: the 2001-05 SDK and melee have it after EXI2_Unreserve.

void EXI2_Init(volatile unsigned char** inputPendingPtrRef, EXICallback monitorCallback) {
}

void EXI2_EnableInterrupts(void) {
}

int EXI2_Poll(void) {
    return 0;
}

AmcExiError EXI2_ReadN(void* bytes, unsigned long length) {
    return AMC_EXI_NO_ERROR;
}

AmcExiError EXI2_WriteN(const void* bytes, unsigned long length) {
    return AMC_EXI_NO_ERROR;
}

void EXI2_Reserve(void) {
}

void EXI2_Unreserve(void) {
}
