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
static u8 DspSlave[0x19E0] ATTRIBUTE_ALIGN(32) = {
#include "assets/DspSlave.inc"
};

u16 DspSlaveLength = sizeof(DspSlave);

DSPTaskInfo DspTask;
u16 DspDramImage[0x1000] ATTRIBUTE_ALIGN(32);

void (*HwDolphin_userCallback)(void);
void* SalAIBufferBase;
volatile u32 SalDspIsDone;
volatile u32 SalLogicIsWaiting;
volatile u32 SalLogicActive;
volatile u32 SalLastTick;
volatile u32 SalDspInitIsDone;
volatile u16 HwIrqLevel;
volatile u32 HwDolphin_oldState;
u8 SalAIBufferIndex;

u32 SalGetStartDelay(void);
void HwEnableIrq(void);
void HwDisableIrq(void);

static inline void callUserCallback(void) {
    if (SalLogicActive) {
        return;
    }
    SalLogicActive = 1;
    OSEnableInterrupts();
    HwDolphin_userCallback();
    OSDisableInterrupts();
    SalLogicActive = 0;
}

void SalCallback(void) {
    SalAIBufferIndex = (SalAIBufferIndex + 1) % 4;
    AIInitDMA(OSCachedToPhysical(SalAIBufferBase) + (SalAIBufferIndex * DMA_BUFFER_LEN), DMA_BUFFER_LEN);
    SalLastTick = OSGetTick();
    if (SalDspIsDone) {
        callUserCallback();
    } else {
        SalLogicIsWaiting = 1;
    }
}

void DspInitCallback(void) {
    SalDspIsDone = TRUE;
    SalDspInitIsDone = TRUE;
}

// TODO: frame-only difference, the original frame is 8 bytes bigger.
void DspResumeCallback(void) {
    PAD_STACK(8);
    SalDspIsDone = TRUE;
    if (SalLogicIsWaiting) {
        SalLogicIsWaiting = FALSE;
        callUserCallback();
    }
}

u32 SalInitAi(void (*callback)(void), u32 unk, u32* outFreq) {
    if ((SalAIBufferBase = salMalloc(DMA_BUFFER_LEN * 4)) != NULL) {
        memset(SalAIBufferBase, 0, DMA_BUFFER_LEN * 4);
        DCFlushRange(SalAIBufferBase, DMA_BUFFER_LEN * 4);
        SalAIBufferIndex = TRUE;
        SalLogicIsWaiting = FALSE;
        SalDspIsDone = TRUE;
        SalLogicActive = FALSE;
        HwDolphin_userCallback = callback;
        AIRegisterDMACallback(SalCallback);
        AIInitDMA(OSCachedToPhysical(SalAIBufferBase) + (SalAIBufferIndex * DMA_BUFFER_LEN), DMA_BUFFER_LEN);
        SynthInfo.numSamples = 0x20;
        *outFreq = 32000;
        MUSY_DEBUG("MusyX AI interface initialized.\n");
        return TRUE;
    }
    return FALSE;
}

void SalStartAi(void) {
    AIStartDMA();
}

u32 SalExitAi(void) {
    AIRegisterDMACallback(NULL);
    AIStopDMA();
    salFree(SalAIBufferBase);
    return TRUE;
}

void* SalAiGetDest(void) {
    u8 index;

    index = (SalAIBufferIndex + 2) % 4;
    return (u8*)SalAIBufferBase + index * DMA_BUFFER_LEN;
}

u32 SalInitDsp(u32 flags) {
    DspTask.iram_mmem_addr = (u16*)DspSlave;
    DspTask.iram_length = DspSlaveLength;
    DspTask.iram_addr = 0;
    DspTask.dram_mmem_addr = DspDramImage;
    DspTask.dram_length = 0x2000;
    DspTask.dram_addr = 0;
    DspTask.dsp_init_vector = 0x10;
    DspTask.dsp_resume_vector = 0x30;
    DspTask.init_cb = (DSPCallback)DspInitCallback;
    DspTask.res_cb = (DSPCallback)DspResumeCallback;
    DspTask.done_cb = NULL;
    DspTask.req_cb = NULL;
    DspTask.priority = 0;
    DSPInit();
    DSPAddTask(&DspTask);
    SalDspInitIsDone = FALSE;
    HwEnableIrq();
    while (!SalDspInitIsDone) {
    }
    HwDisableIrq();
    return TRUE;
}

u32 SalExitDsp(void) {
    DSPHalt();
    while (DSPGetDMAStatus()) {
    }
    DSPReset();
    return TRUE;
}

static void SalStartDsp(u16* cmdList) {
    MUSY_ASSERT(((u32)cmdList & 0x1F) == 0);
    SalDspIsDone = FALSE;
    PPCSync();
    DSPSendMailToDSP(DspCmdFirstSize | 0xBABE0000);
    while (DSPCheckMailToDSP()) {
    }
    DSPSendMailToDSP((u32)cmdList);
    while (DSPCheckMailToDSP()) {
    }
}

void SalCtrlDsp(u16* dest) {
    SalBuildCommandList(dest, SalGetStartDelay());
    SalStartDsp(DspCmdList);
}

u32 SalGetStartDelay(void) {
    return OSTicksToMicroseconds(OSGetTick() - SalLastTick);
}

void HwInitIrq(void) {
    HwDolphin_oldState = OSDisableInterrupts();
    HwIrqLevel = 1;
}

void HwExitIrq(void) {
}

void HwEnableIrq(void) {
    if (--HwIrqLevel == 0) {
        OSRestoreInterrupts(HwDolphin_oldState);
    }
}

void HwDisableIrq(void) {
    if ((HwIrqLevel++) == 0) {
        HwDolphin_oldState = OSDisableInterrupts();
    }
}

u32 HwIRQEnterCritical(void) {
    return OSDisableInterrupts();
}

u32 HwIRQLeaveCritical(void) {
    return OSEnableInterrupts();
}

#ifdef __cplusplus
}
#endif
