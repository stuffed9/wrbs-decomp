#ifndef MUSYX_INTERNAL_H
#define MUSYX_INTERNAL_H

#include <musyx.h>

// Internal MusyX API, shared by the TUs in src/musyx.
// The names are the ones in our symbols.txt, not (yet) the original lowercase ones.

typedef struct SND_PLAYBACKINFO {
    u32 frq;
    u8 stereo;
    u8 bits;
    s8 deviceName[256];
    s8 versionText[256];
} SND_PLAYBACKINFO;

// Older than the 2.0 layout: no studioNum.
typedef struct SYNTH_INFO {
    u32 mixFrq;
    u32 numSamples;
    SND_PLAYBACKINFO pbInfo;
    u8 voiceNum;  // 0x210
    u8 maxMusic;  // 0x211
    u8 maxSFX;    // 0x212
} SYNTH_INFO;

typedef struct SND_FVECTOR {
    f32 x;
    f32 y;
    f32 z;
} SND_FVECTOR;

typedef struct SND_FMATRIX {
    f32 m[3][3];
    f32 t[3];
} SND_FMATRIX;

typedef struct SAL_VOLINFO {
    f32 volL;
    f32 volR;
    f32 volS;
    f32 volAuxAL;
    f32 volAuxAR;
    f32 volAuxAS;
    f32 volAuxBL;
    f32 volAuxBR;
    f32 volAuxBS;
} SAL_VOLINFO;

// hardware.c
extern SND_HOOKS salHooks;

// hw_volconv.c
void SalCalcVolume(u8 voltab_index, SAL_VOLINFO* vi, f32 vol, u32 pan, u32 span, f32 auxa, f32 auxb, u32 itd, u32 dpl2);

// seq.c
extern u8 SndActive;

// seq.c
extern u16 SeqMIDIPriority[8][16];
u32 SeqGetPrivateId(u32 seqId);
void SeqStop(u32 seqId);
void SeqSpeed(u32 seqId, u16 speed);
void SeqContinue(u32 seqId);
void SeqMute(u32 seqId, u32 mask1, u32 mask2);
void SeqVolume(u8 volume, u16 time, u32 seqId, u8 mode);

// hardware.c
void HwDisableIrq(void);
void HwEnableIrq(void);

// hw_dspctrl.c
extern u16 DspCmdFirstSize;
extern u16* DspCmdList;
void SalBuildCommandList(u16* dest, u32 nsDelay);

// synth.c
extern SYNTH_INFO SynthInfo;
extern u8 SynthIdleWaitActive;

s32 HwInit(u32* frq, u8 numVoices, u32 flags);
void HwExit(void);
void DataInitStack(void);
void DataInit(u32 smpBase, u32 smpLength);
void DataExit(void);
void SeqInit(void);
void SynthInit(u32 mixFrq, u8 numVoices);
void SynthExit(void);
void StreamInit(void);
void S3dInit(void);
void S3dExit(void);

u32 SynthGetTicksPerSecond(u32 voice);

void* salMalloc(u32 size);
void salFree(void* addr);

// creverb.c
void ReverbSTDCallback(s32* left, s32* right, s32* surround, _SND_REVSTD_WORK* rv);
s32 ReverbSTDCreate(_SND_REVSTD_WORK* rv, f32 coloration, f32 time, f32 mix, f32 damping, f32 preDelay);
s32 ReverbSTDModify(_SND_REVSTD_WORK* rv, f32 coloration, f32 time, f32 mix, f32 damping, f32 preDelay);

#endif
