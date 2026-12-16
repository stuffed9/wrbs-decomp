#include <dolphin.h>
#include <dolphin/ai.h>
#include <dolphin/dsp.h>
#include "placeholder.h"
#include <musyx_internal.h>
#include <string.h>

#ifdef __cplusplus
extern "C" {
#endif

#define DMA_BUFFER_LEN 0x280

// The DSP program, run by DSPAddTask.
static u8 dspSlave[0x19E0] ATTRIBUTE_ALIGN(32) = {
#include "assets/DspSlave.inc"
};

u16 dspSlaveLength = sizeof(dspSlave);

DSPTaskInfo DspTask;
u16 DspDramImage[0x1000] ATTRIBUTE_ALIGN(32);

void (*HwDolphin_userCallback)(void);
void* salAIBufferBase;
volatile u32 salDspIsDone;
volatile u32 salLogicIsWaiting;
volatile u32 salLogicActive;
volatile u32 salLastTick;
volatile u32 salDspInitIsDone;
volatile u16 hwIrqLevel;
volatile u32 HwDolphin_oldState;
u8 salAIBufferIndex;

u32 salGetStartDelay(void);
void hwEnableIrq(void);
void hwDisableIrq(void);

static inline void callUserCallback(void) {
    if (salLogicActive) {
        return;
    }
    salLogicActive = 1;
    OSEnableInterrupts();
    HwDolphin_userCallback();
    OSDisableInterrupts();
    salLogicActive = 0;
}

void salCallback(void) {
    salAIBufferIndex = (salAIBufferIndex + 1) % 4;
    AIInitDMA(OSCachedToPhysical(salAIBufferBase) + (salAIBufferIndex * DMA_BUFFER_LEN), DMA_BUFFER_LEN);
    salLastTick = OSGetTick();
    if (salDspIsDone) {
        callUserCallback();
    } else {
        salLogicIsWaiting = 1;
    }
}

void dspInitCallback(void) {
    salDspIsDone = TRUE;
    salDspInitIsDone = TRUE;
}

// TODO: frame-only difference, the original frame is 8 bytes bigger.
void dspResumeCallback(void) {
    PAD_STACK(8);
    salDspIsDone = TRUE;
    if (salLogicIsWaiting) {
        salLogicIsWaiting = FALSE;
        callUserCallback();
    }
}

u32 salInitAi(void (*callback)(void), u32 unk, u32* outFreq) {
    if ((salAIBufferBase = salMalloc(DMA_BUFFER_LEN * 4)) != NULL) {
        memset(salAIBufferBase, 0, DMA_BUFFER_LEN * 4);
        DCFlushRange(salAIBufferBase, DMA_BUFFER_LEN * 4);
        salAIBufferIndex = TRUE;
        salLogicIsWaiting = FALSE;
        salDspIsDone = TRUE;
        salLogicActive = FALSE;
        HwDolphin_userCallback = callback;
        AIRegisterDMACallback(salCallback);
        AIInitDMA(OSCachedToPhysical(salAIBufferBase) + (salAIBufferIndex * DMA_BUFFER_LEN), DMA_BUFFER_LEN);
        synthInfo.numSamples = 0x20;
        *outFreq = 32000;
        MUSY_DEBUG("MusyX AI interface initialized.\n");
        return TRUE;
    }
    return FALSE;
}

void salStartAi(void) {
    AIStartDMA();
}

u32 salExitAi(void) {
    AIRegisterDMACallback(NULL);
    AIStopDMA();
    salFree(salAIBufferBase);
    return TRUE;
}

void* salAiGetDest(void) {
    u8 index;

    index = (salAIBufferIndex + 2) % 4;
    return (u8*)salAIBufferBase + index * DMA_BUFFER_LEN;
}

u32 salInitDsp(u32 flags) {
    DspTask.iram_mmem_addr = (u16*)dspSlave;
    DspTask.iram_length = dspSlaveLength;
    DspTask.iram_addr = 0;
    DspTask.dram_mmem_addr = DspDramImage;
    DspTask.dram_length = 0x2000;
    DspTask.dram_addr = 0;
    DspTask.dsp_init_vector = 0x10;
    DspTask.dsp_resume_vector = 0x30;
    DspTask.init_cb = (DSPCallback)dspInitCallback;
    DspTask.res_cb = (DSPCallback)dspResumeCallback;
    DspTask.done_cb = NULL;
    DspTask.req_cb = NULL;
    DspTask.priority = 0;
    DSPInit();
    DSPAddTask(&DspTask);
    salDspInitIsDone = FALSE;
    hwEnableIrq();
    while (!salDspInitIsDone) {
    }
    hwDisableIrq();
    return TRUE;
}

u32 salExitDsp(void) {
    DSPHalt();
    while (DSPGetDMAStatus()) {
    }
    DSPReset();
    return TRUE;
}

static void salStartDsp(u16* cmdList) {
    MUSY_ASSERT(((u32)cmdList & 0x1F) == 0);
    salDspIsDone = FALSE;
    PPCSync();
    DSPSendMailToDSP(dspCmdFirstSize | 0xBABE0000);
    while (DSPCheckMailToDSP()) {
    }
    DSPSendMailToDSP((u32)cmdList);
    while (DSPCheckMailToDSP()) {
    }
}

void salCtrlDsp(u16* dest) {
    salBuildCommandList(dest, salGetStartDelay());
    salStartDsp(dspCmdList);
}

u32 salGetStartDelay(void) {
    return OSTicksToMicroseconds(OSGetTick() - salLastTick);
}

void hwInitIrq(void) {
    HwDolphin_oldState = OSDisableInterrupts();
    hwIrqLevel = 1;
}

void hwExitIrq(void) {
}

void hwEnableIrq(void) {
    if (--hwIrqLevel == 0) {
        OSRestoreInterrupts(HwDolphin_oldState);
    }
}

void hwDisableIrq(void) {
    if ((hwIrqLevel++) == 0) {
        HwDolphin_oldState = OSDisableInterrupts();
    }
}

u32 hwIRQEnterCritical(void) {
    return OSDisableInterrupts();
}

u32 hwIRQLeaveCritical(void) {
    return OSEnableInterrupts();
}

#ifdef __cplusplus
}
#endif
