#ifndef MUSYX_INTERNAL_H
#define MUSYX_INTERNAL_H

#include <musyx.h>

#ifdef __cplusplus
extern "C" {
#endif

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

// snd_math.c
void SalApplyMatrix(const SND_FMATRIX* mat, const SND_FVECTOR* in, SND_FVECTOR* out);
f32 SalNormalizeVector(SND_FVECTOR* vec);

// seq.c
extern u8 SndActive;

// The MIDI set of sound effects (the name is from musyxD.a's assert strings).
#define SYNTH_FX_MIDISET 0xFF

// MusyX's debug checks: musyxD.a calls OSPanic and OSReport from them, the release library compiles them to nothing.
// Each one is still a statement for MWCC's 15-statement inlining gate (tools/musyx_asserts.py lists them).
// The macro names are fabricated.
// MUSY_DEBUG_BUILD (fabricated) gives musyxD.a's versions, to compare our source with the debug library.
#ifdef MUSY_DEBUG_BUILD
#include <dolphin/os.h>
#define MUSY_ASSERT(cond) if (!(cond)) OSPanic(__FILE__, __LINE__, "Failed assertion " #cond)
#define MUSY_ASSERT_MSG(cond, msg) if (!(cond)) OSPanic(__FILE__, __LINE__, msg)
#define MUSY_DEBUG(...) OSReport(__VA_ARGS__)
#else
#define MUSY_ASSERT(cond) ((void)0)
#define MUSY_ASSERT_MSG(cond, msg) ((void)0)
#define MUSY_DEBUG(...) ((void)0)
#endif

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
void HwInitSampleMem(u32 baseAddr, u32 length);
void HwExitSampleMem(void);
void HwSaveSample(void* header, void* data);
void HwRemoveSample(void* header, void* data);
void HwInitSamplePlayback(u32 v, u16 smpID, void* newsmp, u32 set_defadsr, u32 prio, u32 callbackUserValue,
                          u32 setSRC, u8 itdMode);
void HwSetStreamLoopPS(u32 v, u8 ps);
void HwStart(u32 v, u8 studio);
void HwSetPitch(u32 v, u16 speed);
void HwSetVolume(u32 v, u8 table, f32 vol, u32 pan, u32 span, f32 auxa, f32 auxb);
u32 HwGetPos(u32 v);
void HwFlushStream(void* base, u32 offset, u32 bytes, u8 hwStreamHandle);
u8 HwInitStream(u32 len);
void HwExitStream(u8 id);
void* HwGetStreamPlayBuffer(u8 hwStreamHandle);
void StreamHandle(void);
void StreamCorrectLoops(void);

// hw_dspctrl.c
extern u16 DspCmdFirstSize;
extern u16* DspCmdList;
void SalBuildCommandList(u16* dest, u32 nsDelay);

typedef struct CTRL_SOURCE {
    u8 midiCtrl;
    u8 combine;
    u16 pad;
    s32 scale;
} CTRL_SOURCE;

typedef struct CTRL_DEST {
    CTRL_SOURCE source[4];
    u16 oldValue;
    u8 numSource;
    u8 pad;
} CTRL_DEST; // 0x24

typedef struct SYNTH_LFO {
    u32 time;
    u32 period;
    s16 value;
    s16 lastValue;
} SYNTH_LFO; // 0xC

typedef struct VID_LIST {
    struct VID_LIST* next;
    struct VID_LIST* prev;
    u32 vid;  // 0x8
    u32 root; // 0xC
} VID_LIST;

typedef struct MSTEP {
    u32 para[2];
} MSTEP;

typedef struct ADSR_VARS {
    u8 mode;            // 0x0
    u8 state;           // 0x1
    u32 cnt;            // 0x4
    s32 currentVolume;  // 0x8
    s32 currentIndex;   // 0xC
    s32 currentDelta;   // 0x10
    union {
        struct {
            u32 aTime;  // 0x14
            u32 dTime;  // 0x18
            u16 sLevel; // 0x1C
            u32 rTime;  // 0x20
            u16 cutOff; // 0x24
            u8 aMode;   // 0x26
        } dls;
        struct {
            u32 aTime;
            u32 dTime;
            u16 sLevel;
            u32 rTime;
        } linear;
    } data;
} ADSR_VARS; // 0x28

typedef struct SYNTH_QUEUE {
    struct SYNTH_QUEUE* next; // 0x0
    struct SYNTH_QUEUE* prev; // 0x4
    u8 voice;                 // 0x8
    u8 jobTabIndex;           // 0x9
} SYNTH_QUEUE; // 0xC

typedef struct CALL_STACK_ENTRY {
    MSTEP* addr;
    MSTEP* curAddr;
} CALL_STACK_ENTRY;

// The 2.0 layout (see refs/pkmn-colosseum) up to 0x124, then 4 bytes bigger: the extra word is somewhere in 0x124-0x12F.
// pack(4): cFlags is a u64 at 0x114, not 8-aligned.
#pragma pack(4)
typedef struct SYNTH_VOICE {
    SYNTH_QUEUE lowPrecisionJob;            // 0x0
    SYNTH_QUEUE zeroOffsetJob;              // 0xC
    SYNTH_QUEUE eventJob;                   // 0x18
    u64 lastLowCallTime;                    // 0x24
    u64 lastZeroCallTime;                   // 0x2C
    MSTEP* addr;                            // 0x34
    MSTEP* curAddr;                         // 0x38
    struct SYNTH_VOICE* nextMacActive;      // 0x3C
    struct SYNTH_VOICE* prevMacActive;      // 0x40
    struct SYNTH_VOICE* nextTimeQueueMacro; // 0x44
    struct SYNTH_VOICE* prevTimeQueueMacro; // 0x48
    s32 macState;                           // 0x4C
    MSTEP* trapEventAddr[3];                // 0x50
    MSTEP* trapEventCurAddr[3];             // 0x5C
    u8 trapEventAny;                        // 0x68
    u8 pad_69[3];
    CALL_STACK_ENTRY callStack[4];          // 0x6C
    u8 callStackEntryNum;                   // 0x8C
    u8 callStackIndex;                      // 0x8D
    u8 pad_8E[2];
    u64 macStartTime;                       // 0x90
    u64 wait;                               // 0x98
    u64 waitTime;                           // 0xA0
    u8 timeUsedByInput;                     // 0xA8
    u8 pad_A9;
    u16 loop;                               // 0xAA
    s32 local_vars[16];                     // 0xAC
    u32 child;                              // 0xEC
    u32 parent;                             // 0xF0
    u32 id;                                 // 0xF4
    VID_LIST* vidList;                      // 0xF8
    VID_LIST* vidMasterList;                // 0xFC
    u16 allocId;                            // 0x100
    u16 macroId;                            // 0x102
    u8 keyGroup;                            // 0x104
    u32 lastVID;                            // 0x108
    u8 prio;                                // 0x10C
    u16 ageSpeed;                           // 0x10E
    u32 age;                                // 0x110
    u64 cFlags;                             // 0x114
    u8 block;                               // 0x11C
    u8 fxFlag;                              // 0x11D
    u8 vGroup;                              // 0x11E
    u8 studio;                              // 0x11F
    u8 track;                               // 0x120
    u8 midi;                                // 0x121
    u8 midiSet;                             // 0x122
    u8 section;                             // 0x123
    u32 unk_124;                            // 0x124 TODO: not in the 2.0 layout; McmdStartSample sets it to the SAMPLE_INFO addr
    u32 sInfo;                              // 0x128
    u32 playFrq;                            // 0x12C
    u16 curNote;                            // 0x130
    s8 curDetune;                           // 0x132
    u8 orgNote;                             // 0x133
    u8 lastNote;                            // 0x134
    u8 portType;                            // 0x135
    u16 portLastCtrlState;                  // 0x136
    u32 portDuration;                       // 0x138
    u32 portCurPitch;                       // 0x13C
    u32 portTime;                           // 0x140
    u8 vibKeyRange;                         // 0x144
    u8 vibCentRange;                        // 0x145
    u32 vibPeriod;                          // 0x148
    u32 vibCurTime;                         // 0x14C
    s32 vibCurOffset;                       // 0x150
    s16 vibModAddScale;                     // 0x154
    u32 volume;                             // 0x158
    u32 orgVolume;                          // 0x15C
    f32 lastVolFaderScale;                  // 0x160
    u32 lastPan;                            // 0x164
    u32 lastSPan;                           // 0x168
    f32 treCurScale;                        // 0x16C
    u16 treScale;                           // 0x170
    u16 treModAddScale;                     // 0x172
    u32 panning[2];                         // 0x174
    s32 panDelta[2];                        // 0x17C
    u32 panTarget[2];                       // 0x184
    u32 panTime[2];                         // 0x18C
    u8 revVolScale;                         // 0x194
    u8 revVolOffset;                        // 0x195
    u8 volTable;                            // 0x196
    u8 itdMode;                             // 0x197
    s32 envDelta;                           // 0x198
    u32 envTarget;                          // 0x19C
    u32 envCurrent;                         // 0x1A0
    u32 sweepOff[2];                        // 0x1A4
    s32 sweepAdd[2];                        // 0x1AC
    s32 sweepCnt[2];                        // 0x1B4
    u8 sweepNum[2];                         // 0x1BC
    SYNTH_LFO lfo[2];                       // 0x1C0
    u8 lfoUsedByInput[2];                   // 0x1D8
    u8 pbLowerKeyRange;                     // 0x1DA
    u8 pbUpperKeyRange;                     // 0x1DB
    u16 pbLast;                             // 0x1DC
    ADSR_VARS pitchADSR;                    // 0x1E0
    s16 pitchADSRRange;                     // 0x208
    u16 curPitch;                           // 0x20A
    u8 setup_vol;                           // 0x20C
    u8 setup_pan;                           // 0x20D
    u8 setup_midi;                          // 0x20E
    u8 setup_midiSet;                       // 0x20F
    u8 setup_section;                       // 0x210
    u8 setup_track;                         // 0x211
    u8 setup_vGroup;                        // 0x212
    u8 setup_studio;                        // 0x213
    u8 setup_itdMode;                       // 0x214
    u32 midiDirtyFlags;                     // 0x218
    CTRL_DEST inpVolume;                    // 0x21C
    CTRL_DEST inpPanning;                   // 0x240
    CTRL_DEST inpSurroundPanning;           // 0x264
    CTRL_DEST inpPitchBend;                 // 0x288
    CTRL_DEST inpDoppler;                   // 0x2AC
    CTRL_DEST inpModulation;                // 0x2D0
    CTRL_DEST inpPedal;                     // 0x2F4
    CTRL_DEST inpPortamento;                // 0x318
    CTRL_DEST inpPreAuxA;                   // 0x33C
    CTRL_DEST inpReverb;                    // 0x360
    CTRL_DEST inpPreAuxB;                   // 0x384
    CTRL_DEST inpPostAuxB;                  // 0x3A8
    CTRL_DEST inpTremolo;                   // 0x3CC
    u8 mesgNum;                             // 0x3F0
    u8 mesgRead;                            // 0x3F1
    u8 mesgWrite;                           // 0x3F2
    s32 mesgQueue[4];                       // 0x3F4
    u16 curOutputVolume;                    // 0x404
} SYNTH_VOICE; // 0x408
#pragma pack()

typedef struct SAMPLE_INFO {
    u32 info;
    void* addr;
    void* extraData;
    u32 offset;
    u32 length;
    u32 loop;
    u32 loopLength;
    u8 compType; // 0x1C
} SAMPLE_INFO; // 0x20

// ADSR parameters passed to HwSetADSR: linear (mode 0) or DLS (modes 1 and 2).
typedef struct ADSR_INFO {
    union {
        struct {
            s32 atime;
            s32 dtime;
            u16 slevel;
            u16 rtime;
            s32 ascale;
            s32 dscale;
        } dls;
        struct {
            u16 atime;
            u16 dtime;
            u16 slevel;
            u16 rtime;
        } linear;
    } data;
} ADSR_INFO;

// The DSP parameter block of a voice, 0xBA bytes, read by the DSP slave.
typedef struct _PBMIX {
    u16 vL, vDeltaL;
    u16 vR, vDeltaR;
    u16 vAuxAL, vDeltaAuxAL;
    u16 vAuxAR, vDeltaAuxAR;
    u16 vAuxBL, vDeltaAuxBL;
    u16 vAuxBR, vDeltaAuxBR;
    u16 vAuxBS, vDeltaAuxBS;
    u16 vS, vDeltaS;
    u16 vAuxAS, vDeltaAuxAS;
} _PBMIX;

typedef struct _PBITD {
    u16 flag;
    u16 bufferHi, bufferLo;
    u16 shiftL, shiftR;
    u16 targetShiftL, targetShiftR;
} _PBITD;

typedef struct _PBUPDATE {
    u16 updNum[5];
    u16 dataHi, dataLo;
} _PBUPDATE;

typedef struct _PBDPOP {
    u16 aL, aAuxAL, aAuxBL;
    u16 aR, aAuxAR, aAuxBR;
    u16 aS, aAuxAS, aAuxBS;
} _PBDPOP;

typedef struct _PBVE {
    u16 currentVolume;
    u16 currentDelta;
} _PBVE;

typedef struct _PBFIR {
    u16 numCoefs;
    u16 coefsHi, coefsLo;
} _PBFIR;

typedef struct _PBADDR {
    u16 loopFlag;
    u16 format;
    u16 loopAddressHi, loopAddressLo;
    u16 endAddressHi, endAddressLo;
    u16 currentAddressHi, currentAddressLo;
} _PBADDR;

typedef struct _PBADPCM {
    u16 a[8][2];
    u16 gain;
    u16 pred_scale;
    u16 yn1, yn2;
} _PBADPCM;

typedef struct _PBSRC {
    u16 ratioHi, ratioLo;
    u16 currentAddressFrac;
    u16 last_samples[4];
} _PBSRC;

typedef struct _PBADPCMLOOP {
    u16 loop_pred_scale;
    u16 loop_yn1, loop_yn2;
} _PBADPCMLOOP;

typedef struct _PB {
    u16 nextHi, nextLo;
    u16 currHi, currLo;
    u16 srcSelect;
    u16 coefSelect;
    u16 mixerCtrl;
    u16 state;
    u16 loopType;
    _PBMIX mix;
    _PBITD itd;
    _PBUPDATE update;
    _PBDPOP dpop;
    _PBVE ve;
    _PBFIR fir;
    _PBADDR addr;
    _PBADPCM adpcm;
    _PBSRC src;
    _PBADPCMLOOP adpcmLoop;
} _PB; // 0xBA

// Older than the 2.0 layout: no virtualSampleID, and one byte fewer between state and studio.
typedef struct DSPvoice {
    _PB* pb;
    void* patchData;
    void* itdBuffer;
    struct DSPvoice* next;
    struct DSPvoice* prev;
    struct DSPvoice* nextAlien;
    u32 mesgCallBackUserValue; // 0x18
    u32 prio;                  // 0x1C
    u32 currentAddr;           // 0x20
    u32 changed[5];            // 0x24
    u32 pitch[5];              // 0x38
    u16 volL;                  // 0x4C
    u16 volR;
    u16 volS;
    u16 volLa;                 // 0x52
    u16 volRa;
    u16 volSa;
    u16 volLb;                 // 0x58
    u16 volRb;
    u16 volSb;
    u16 lastVolL;              // 0x5E
    u16 lastVolR;
    u16 lastVolS;
    u16 lastVolLa;
    u16 lastVolRa;
    u16 lastVolSa;
    u16 lastVolLb;
    u16 lastVolRb;
    u16 lastVolSb;
    u16 smp_id;                // 0x70
    SAMPLE_INFO smp_info;      // 0x74
    u8 pad_94[0xC];            // TODO: vSampleInfo in the 2.0 layout
    u8 streamLoopPS;           // 0xA0
    ADSR_VARS adsr;            // 0xA4
    u16 srcTypeSelect;         // 0xCC
    u16 srcCoefSelect;         // 0xCE
    u16 itdShiftL;             // 0xD0
    u16 itdShiftR;             // 0xD2
    u8 singleOffset;           // 0xD4
    struct {
        u32 posHi;
        u32 posLo;
        u32 pitch;
    } playInfo;                // 0xD8
    struct {
        u8 pitch;
        u8 vol;
        u8 volA;
        u8 volB;
    } lastUpdate;              // 0xE4
    u8 state;                  // 0xE8
    u8 postBreak;              // 0xE9 (the 2.0 layout also has startupBreak)
    u8 studio;                 // 0xEA
    u32 flags;                 // 0xEC
} DSPvoice; // 0xF0

typedef void (*SND_AUX_CALLBACK)(u8 reason, SND_AUX_INFO* info, void* user);

typedef struct DSPhostDPop {
    s32 l;
    s32 r;
    s32 s;
    s32 lA;
    s32 rA;
    s32 sA;
    s32 lB;
    s32 rB;
    s32 sB;
} DSPhostDPop;

typedef struct DSPinput {
    u8 studio;
    u16 vol;
    u16 volA;
    u16 volB;
    SND_STUDIO_INPUT* desc;
} DSPinput;

typedef struct DSPstudioinfo {
    void* spb;
    DSPhostDPop hostDPopSum;
    s32* main[2];
    s32* auxA[3];
    s32* auxB[3];
    DSPvoice* voiceRoot;
    DSPvoice* alienVoiceRoot;
    u8 state;     // 0x50
    u8 isMaster;
    u8 numInputs;
    s32 type;     // 0x54
    DSPinput in[7];
    SND_AUX_CALLBACK auxAHandler; // 0xAC
    SND_AUX_CALLBACK auxBHandler; // 0xB0
    void* auxAUser;               // 0xB4
    void* auxBUser;               // 0xB8
} DSPstudioinfo; // 0xBC

// hw_dspctrl.c
extern DSPvoice* DspVoice;
extern DSPstudioinfo DspStudio[];
extern u32 DspHRTFOn;
extern void (*SalMessageCallback)(u32 mesg, u32 voiceID);
u32 SalInitDspCtrl(u8 numVoices, u32 defaultStudioDPL2);
u32 SalExitDspCtrl(void);
void SalActivateStudio(u8 studio, u32 isMaster, u32 type);
void SalDeactivateStudio(u8 studio);
void SalActivateVoice(DSPvoice* dsp_vptr, u8 studio);
void SalDeactivateVoice(DSPvoice* dsp_vptr);
u32 SalAddStudioInput(DSPstudioinfo* stp, SND_STUDIO_INPUT* desc);
u32 SalRemoveStudioInput(DSPstudioinfo* stp, SND_STUDIO_INPUT* desc);
void SalHandleAuxProcessing(void);

// hw_dolphin.c
u32 SalInitAi(void (*callback)(void), u32 unk, u32* outFreq);
void SalStartAi(void);
u32 SalExitAi(void);
void* SalAiGetDest(void);
u32 SalInitDsp(u32 flags);
u32 SalExitDsp(void);
void SalCtrlDsp(u16* dest);
void HwInitIrq(void);
void HwExitIrq(void);
u32 HwIRQEnterCritical(void);
u32 HwIRQLeaveCritical(void);

// hw_aramdma.c
void AramUploadData(void* mram, u32 aram, u32 len, u32 highPrio);
void AramSyncTransferQueue(void);
void AramInit(u32 length);
void AramExit(void);
void* AramStoreData(void* src, u32 len);
void AramRemoveData(void* aram, u32 len);
u8 AramAllocateStreamBuffer(u32 len);
u32 AramGetStreamBufferAddress(u8 id, u32* len);
void AramFreeStreamBuffer(u8 id);

// hardware.c
extern u8 SalFrame;
extern u8 SalAuxFrame;
extern u8 SalNumVoices;
extern u8 SalTimeOffset;

// synth_dbtab.c data
extern u16 DspAttenuationTab[194];
extern u8 DspScale2IndexTab[1024];

// synth_adsr.c
u32 AdsrConvertTimeCents(s32 tc);
u32 SalChangeADSRState(ADSR_VARS* adsr);
u32 AdsrSetup(ADSR_VARS* adsr);
u32 AdsrStartRelease(ADSR_VARS* adsr, u32 rtime);
u32 AdsrRelease(ADSR_VARS* adsr);
u32 AdsrHandle(ADSR_VARS* adsr, u16* adsr_start, u16* adsr_delta);
u32 AdsrHandleLowPrecision(ADSR_VARS* adsr, u16* adsr_start, u16* adsr_delta);

// synth.c
extern SYNTH_INFO SynthInfo;
extern SYNTH_VOICE* SynthVoice;
extern u64 SynthRealTime;
void SynthKeyStateUpdate(SYNTH_VOICE* svoice);
s16 VarGet(SYNTH_VOICE* svoice, u32 ctrl, u8 index);

// Defined in the .bss of another TU.
extern CTRL_DEST InpAuxA[4][4];
extern CTRL_DEST InpAuxB[4][4];

// snd_midictrl.c
typedef struct CHANNEL_DEFAULTS {
    u8 pbRange;
} CHANNEL_DEFAULTS;
void InpSetGlobalMIDIDirtyFlag(u8 chan, u8 midiSet, s32 flag);
void InpSetMidiCtrl(u8 ctrl, u8 channel, u8 set, u8 value);
void InpSetMidiCtrl14(u8 ctrl, u8 channel, u8 set, u16 value);
void InpResetMidiCtrl(u8 ch, u8 set, u32 coldReset);
u16 InpGetMidiCtrl(u8 ctrl, u8 channel, u8 set);
CHANNEL_DEFAULTS* InpGetChannelDefaults(u8 midi, u8 midiSet);
void InpResetChannelDefaults(u8 midi, u8 midiSet);
void InpAddCtrl(CTRL_DEST* dest, u8 ctrl, s32 scale, u8 comb, u32 isVar);
void InpFXCopyCtrl(u8 ctrl, SYNTH_VOICE* dvoice, SYNTH_VOICE* svoice);
void InpSetMidiLastNote(u8 midi, u8 midiSet, u8 key);
u8 InpGetMidiLastNote(u8 midi, u8 midiSet);
void InpSetMidiPortState(u8 midi, u8 midiSet, u8 state);
u8 InpGetMidiPortState(u8 midi, u8 midiSet);
u16 InpGetVolume(SYNTH_VOICE* svoice);
u16 InpGetPanning(SYNTH_VOICE* svoice);
u16 InpGetSurPanning(SYNTH_VOICE* svoice);
u16 InpGetPitchBend(SYNTH_VOICE* svoice);
u16 InpGetDoppler(SYNTH_VOICE* svoice);
u16 InpGetModulation(SYNTH_VOICE* svoice);
u16 InpGetPedal(SYNTH_VOICE* svoice);
u16 InpGetPortamento(SYNTH_VOICE* svoice);
u16 InpGetPreAuxA(SYNTH_VOICE* svoice);
u16 InpGetReverb(SYNTH_VOICE* svoice);
u16 InpGetPreAuxB(SYNTH_VOICE* svoice);
u16 InpGetPostAuxB(SYNTH_VOICE* svoice);
u16 InpGetTremolo(SYNTH_VOICE* svoice);
u16 InpGetAuxA(u8 studio, u8 index, u8 midi, u8 midiSet);
u16 InpGetAuxB(u8 studio, u8 index, u8 midi, u8 midiSet);
void InpInit(SYNTH_VOICE* svoice);
u8 InpTranslateExCtrl(u8 ctrl);
u16 InpGetExCtrl(SYNTH_VOICE* svoice, u8 ctrl);
void InpSetExCtrl(SYNTH_VOICE* svoice, u8 ctrl, s16 v);
extern u8 SynthIdleWaitActive;

s32 HwInit(u32* frq, u16 numVoices, u32 flags);
void HwExit(void);
void DataInitStack(void);

// Pool data of a sound group (macros, curves, keymaps, layers), found by s_data.c and consumed by synthdata.c.
typedef struct MusyxLayer {
    u16 id;
    u8 keyLow;
    u8 keyHigh;
    s8 transpose;
    u8 volume;
    s16 priorityOffset;
    u8 panning;
    u8 reserved[3];
} MusyxLayer;

typedef struct MusyxKeymap {
    u16 id;
    s8 transpose;
    u8 panning;
    s16 priorityOffset;
    u8 reserved[2];
} MusyxKeymap;

typedef struct MusyxPoolEntry {
    u32 nextOffset;
    u16 id;
    u16 reserved;
    union {
        struct {
            u32 count;
            MusyxLayer entries[1];
        } layer;
        MusyxKeymap keymaps[128];
        u8 curve[1];
        u32 macros[1][2];
    } data;
} MusyxPoolEntry;

typedef struct MusyxPoolData {
    u32 macroOffset;
    u32 curveOffset;
    u32 keymapOffset;
    u32 layerOffset;
} MusyxPoolData;

void* SndBSearch(void* key, void* base, s32 count, u32 size, s32 (*cmp)(void* key, void* elem));

// synthdata.c
s32 DataInsertMacro(u16 id, void* data);
s32 DataRemoveMacro(u16 id);
s32 DataInsertKeymap(u16 id, void* data);
s32 DataRemoveKeymap(u16 id);
s32 DataInsertLayer(u16 id, void* data, u16 count);
s32 DataRemoveLayer(u16 id);
s32 DataInsertCurve(u16 id, void* data);
s32 DataRemoveCurve(u16 id);
s32 DataAddSampleReference(u16 id);
s32 DataRemoveSampleReference(u16 id);
struct SDIR_DATA;
u32 DataInsertSDir(struct SDIR_DATA* sdir, void* smp_data);
s32 DataInsertFX(u16 gid, struct FX_TAB* fx, u16 num);
s32 DataRemoveFX(u16 gid);

// seq.c, synth.c, snd3d.c, hardware.c
struct PAGE;
struct MIDISETUP;
struct SND_PLAYPARA;
u32 SeqStartPlay(struct PAGE* norm, struct PAGE* drum, struct MIDISETUP* midiSetup, u32* song, struct SND_PLAYPARA* para,
                 u8 studio, u16 sgid);
void SeqKillInstancesByGroupID(u16 gid);
void SynthKillVoicesByMacroReferences(u16* ref);
void* HwTransAddr(void* samples);
void HwSyncSampleMem(void);

// s_data.c
u32 SeqPlaySong(u16 sgid, u16 sid, void* arrfile, struct SND_PLAYPARA* para, u8 irq_call, u8 studio);
void DataInit(u32 smpBase, u32 smpLength);
void DataExit(void);
void SeqInit(void);
void SynthInit(u32 mixFrq, u32 numVoices);
void SynthExit(void);
void StreamInit(void);
void S3dInit(void);
void S3dExit(void);

u32 SynthGetTicksPerSecond(SYNTH_VOICE* svoice);

typedef struct SYNTH_ITD {
    u8 music;
    u8 sfx;
} SYNTH_ITD;

typedef struct FX_TAB {
    u16 id;
    u16 macro;
    u8 maxVoices;
    u8 priority;
    u8 volume;
    u8 panning;
    u8 key;
    u8 vGroup; // 0x9
} FX_TAB;

// synth.c
extern u8 SynthIsMono;
extern u8 SynthHasSurround;
extern SYNTH_ITD SynthITDDefault[4];
extern u8 SynthAuxAMIDI[4];
extern u8 SynthAuxAMIDISet[4];
extern u8 SynthAuxBMIDI[4];
extern u8 SynthAuxBMIDISet[4];
SND_VOICEID SynthFXStart(u16 fid, u8 vol, u8 pan, u8 studio, u32 itd);
u32 SynthFXSetCtrl(SND_VOICEID vid, u8 ctrl, u8 value);
u32 SynthFXSetCtrl14(SND_VOICEID vid, u8 ctrl, u16 value);
u32 SynthSendKeyOff(SND_VOICEID vid);
u32 SynthStartSound(u16 id, u8 priority, u8 maxVoices, u8 key, u8 volume, u8 panning, u8 midi, u8 midiSet,
                      u8 section, u16 step, u16 trackId, u8 vGroup, s16 priorityOffset, u8 studio, u32 itd);
void SynthSetBpm(u32 bpm, u8 seqId, u8 secIndex);
u32 SynthIsFadeOutActive(u8 vGroup);
extern u8 SynthTrackVolume[64];
void SynthActivateStudio(u8 studio, u32 isMaster, u32 type);
void SynthDeactivateStudio(u8 studio);
void SynthAddStudioInput(u8 studio, SND_STUDIO_INPUT* in_desc);
void SynthRemoveStudioInput(u8 studio, SND_STUDIO_INPUT* in_desc);
void SynthVolume(u8 volume, u16 time, u8 vGroup, u8 seqMode, u32 seqId);
void SynthSetMusicVolumeType(u8 vGroup, u8 type);
void SynthKillAllVoices(u8 musiconly);
s32 VoiceKillSound(u32 vid);
u32 VidGetInternalId(u32 vid);
void SeqKillAllInstances(void);
void S3dKillAllEmitter(void);
void S3dKillEmitterByFXID(FX_TAB* fxTab, u32 num);
FX_TAB* DataGetFX(u16 fid);

// Defined in the .bss of another TU, probably synth.c: snd_synthapi.c addresses them without a pooled base.
extern s32 SynthGlobalVariable[16];
extern SND_AUX_CALLBACK SynthAuxACallback[4];
extern void* SynthAuxAUser[4];
extern SND_AUX_CALLBACK SynthAuxBCallback[4];
extern void* SynthAuxBUser[4];

// hardware.c, hw_dspctrl.c
u32 HwGlobalActivity(void);
u32 HwIsActive(u32 v);
void HwOff(u32 v);
void HwDisableHRTF(void);
void HwActivateStudio(u8 studio, u32 isMaster, u32 type);
void HwDeactivateStudio(u8 studio);
u32 HwAddInput(u8 studio, SND_STUDIO_INPUT* in_desc);
u32 HwRemoveInput(u8 studio, SND_STUDIO_INPUT* in_desc);
void HwSetAuxProcessingCallbacks(u8 studio, SND_AUX_CALLBACK auxA, void* userA, SND_AUX_CALLBACK auxB, void* userB);
void HwSetPriority(u32 v, u32 prio);
void HwRelease(u32 v);
void HwBreak(u32 v);

// synthmacros.c, stream.c
void MacMakeInactive(SYNTH_VOICE* svoice, s32 newState);
void StreamKill(u32 voice);

// synthvoice.c
void VidInit(void);
VID_LIST* Get_vidlist(u32 vid);
void VidRemoveVoiceReferences(SYNTH_VOICE* svoice);
u32 VidMakeRoot(SYNTH_VOICE* svoice);
u32 VidMakeNew(SYNTH_VOICE* svoice, u32 isMaster);
void VoiceRemovePriority(SYNTH_VOICE* svoice);
void VoiceSetPriority(SYNTH_VOICE* svoice, u8 prio);
u32 VoiceAllocate(u8 priority, u8 maxVoices, u16 allocId, u8 fxFlag);
void VoiceFree(SYNTH_VOICE* svoice);
void SynthInitAllocationAids(void);
u32 VoiceBlock(u8 prio);
void VoiceUnblock(u32 voice);
void VoiceKill(u32 vi);
u32 VoiceIsLastStarted(SYNTH_VOICE* svoice);
void VoiceSetLastStarted(SYNTH_VOICE* svoice);
void VoiceResetLastStarted(SYNTH_VOICE* svoice);
void VoiceInitLastStarted(void);

void* salMalloc(u32 size);
void salFree(void* addr);

// creverb.c
void ReverbSTDCallback(s32* left, s32* right, s32* surround, _SND_REVSTD_WORK* rv);
s32 ReverbSTDCreate(_SND_REVSTD_WORK* rv, f32 coloration, f32 time, f32 mix, f32 damping, f32 preDelay);
s32 ReverbSTDModify(_SND_REVSTD_WORK* rv, f32 coloration, f32 time, f32 mix, f32 damping, f32 preDelay);

#ifdef __cplusplus
}
#endif

#endif
