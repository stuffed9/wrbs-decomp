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
void salCalcVolume(u8 voltab_index, SAL_VOLINFO* vi, f32 vol, u32 pan, u32 span, f32 auxa, f32 auxb, u32 itd, u32 dpl2);

// snd_math.c
void salApplyMatrix(const SND_FMATRIX* mat, const SND_FVECTOR* in, SND_FVECTOR* out);
f32 salNormalizeVector(SND_FVECTOR* vec);

// seq.c
extern u8 sndActive;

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
extern u16 seqMIDIPriority[8][16];
u32 seqGetPrivateId(u32 seqId);
void seqStop(u32 seqId);
void seqSpeed(u32 seqId, u16 speed);
void seqContinue(u32 seqId);
void seqMute(u32 seqId, u32 mask1, u32 mask2);
void seqVolume(u8 volume, u16 time, u32 seqId, u8 mode);

// hardware.c
void hwDisableIrq(void);
void hwEnableIrq(void);
void hwInitSampleMem(u32 baseAddr, u32 length);
void hwExitSampleMem(void);
void hwSaveSample(void* header, void* data);
void hwRemoveSample(void* header, void* data);
void hwInitSamplePlayback(u32 v, u16 smpID, void* newsmp, u32 set_defadsr, u32 prio, u32 callbackUserValue,
                          u32 setSRC, u8 itdMode);
void hwSetStreamLoopPS(u32 v, u8 ps);
void hwStart(u32 v, u8 studio);
void hwSetPitch(u32 v, u16 speed);
void hwSetVolume(u32 v, u8 table, f32 vol, u32 pan, u32 span, f32 auxa, f32 auxb);
u32 hwGetPos(u32 v);
void hwFlushStream(void* base, u32 offset, u32 bytes, u8 hwStreamHandle);
u8 hwInitStream(u32 len);
void hwExitStream(u8 id);
void* hwGetStreamPlayBuffer(u8 hwStreamHandle);
void streamHandle(void);
void streamCorrectLoops(void);

// hw_dspctrl.c
extern u16 dspCmdFirstSize;
extern u16* dspCmdList;
void salBuildCommandList(u16* dest, u32 nsDelay);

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
    u32 unk_124;                            // 0x124 TODO: not in the 2.0 layout; mcmdStartSample sets it to the SAMPLE_INFO addr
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

// ADSR parameters passed to hwSetADSR: linear (mode 0) or DLS (modes 1 and 2).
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
extern DSPvoice* dspVoice;
extern DSPstudioinfo dspStudio[];
extern u32 dspHRTFOn;
extern void (*salMessageCallback)(u32 mesg, u32 voiceID);
u32 salInitDspCtrl(u8 numVoices, u32 defaultStudioDPL2);
u32 salExitDspCtrl(void);
void salActivateStudio(u8 studio, u32 isMaster, u32 type);
void salDeactivateStudio(u8 studio);
void salActivateVoice(DSPvoice* dsp_vptr, u8 studio);
void salDeactivateVoice(DSPvoice* dsp_vptr);
u32 salAddStudioInput(DSPstudioinfo* stp, SND_STUDIO_INPUT* desc);
u32 salRemoveStudioInput(DSPstudioinfo* stp, SND_STUDIO_INPUT* desc);
void salHandleAuxProcessing(void);

// hw_dolphin.c
u32 salInitAi(void (*callback)(void), u32 unk, u32* outFreq);
void salStartAi(void);
u32 salExitAi(void);
void* salAiGetDest(void);
u32 salInitDsp(u32 flags);
u32 salExitDsp(void);
void salCtrlDsp(u16* dest);
void hwInitIrq(void);
void hwExitIrq(void);
u32 hwIRQEnterCritical(void);
u32 hwIRQLeaveCritical(void);

// hw_aramdma.c
void aramUploadData(void* mram, u32 aram, u32 len, u32 highPrio);
void aramSyncTransferQueue(void);
void aramInit(u32 length);
void aramExit(void);
void* aramStoreData(void* src, u32 len);
void aramRemoveData(void* aram, u32 len);
u8 aramAllocateStreamBuffer(u32 len);
u32 aramGetStreamBufferAddress(u8 id, u32* len);
void aramFreeStreamBuffer(u8 id);

// hardware.c
extern u8 salFrame;
extern u8 salAuxFrame;
extern u8 salNumVoices;
extern u8 salTimeOffset;

// synth_dbtab.c data
extern u16 dspAttenuationTab[194];
extern u8 dspScale2IndexTab[1024];

// synth_adsr.c
u32 adsrConvertTimeCents(s32 tc);
u32 salChangeADSRState(ADSR_VARS* adsr);
u32 adsrSetup(ADSR_VARS* adsr);
u32 adsrStartRelease(ADSR_VARS* adsr, u32 rtime);
u32 adsrRelease(ADSR_VARS* adsr);
u32 adsrHandle(ADSR_VARS* adsr, u16* adsr_start, u16* adsr_delta);
u32 adsrHandleLowPrecision(ADSR_VARS* adsr, u16* adsr_start, u16* adsr_delta);

// synth.c
extern SYNTH_INFO synthInfo;
extern SYNTH_VOICE* synthVoice;
extern u64 synthRealTime;
void synthKeyStateUpdate(SYNTH_VOICE* svoice);
s16 varGet(SYNTH_VOICE* svoice, u32 ctrl, u8 index);

// Defined in the .bss of another TU.
extern CTRL_DEST inpAuxA[4][4];
extern CTRL_DEST inpAuxB[4][4];

// snd_midictrl.c
typedef struct CHANNEL_DEFAULTS {
    u8 pbRange;
} CHANNEL_DEFAULTS;
void inpSetGlobalMIDIDirtyFlag(u8 chan, u8 midiSet, s32 flag);
void inpSetMidiCtrl(u8 ctrl, u8 channel, u8 set, u8 value);
void inpSetMidiCtrl14(u8 ctrl, u8 channel, u8 set, u16 value);
void inpResetMidiCtrl(u8 ch, u8 set, u32 coldReset);
u16 inpGetMidiCtrl(u8 ctrl, u8 channel, u8 set);
CHANNEL_DEFAULTS* inpGetChannelDefaults(u8 midi, u8 midiSet);
void inpResetChannelDefaults(u8 midi, u8 midiSet);
void inpAddCtrl(CTRL_DEST* dest, u8 ctrl, s32 scale, u8 comb, u32 isVar);
void inpFXCopyCtrl(u8 ctrl, SYNTH_VOICE* dvoice, SYNTH_VOICE* svoice);
void inpSetMidiLastNote(u8 midi, u8 midiSet, u8 key);
u8 inpGetMidiLastNote(u8 midi, u8 midiSet);
void inpSetMidiPortState(u8 midi, u8 midiSet, u8 state);
u8 inpGetMidiPortState(u8 midi, u8 midiSet);
u16 inpGetVolume(SYNTH_VOICE* svoice);
u16 inpGetPanning(SYNTH_VOICE* svoice);
u16 inpGetSurPanning(SYNTH_VOICE* svoice);
u16 inpGetPitchBend(SYNTH_VOICE* svoice);
u16 inpGetDoppler(SYNTH_VOICE* svoice);
u16 inpGetModulation(SYNTH_VOICE* svoice);
u16 inpGetPedal(SYNTH_VOICE* svoice);
u16 inpGetPortamento(SYNTH_VOICE* svoice);
u16 inpGetPreAuxA(SYNTH_VOICE* svoice);
u16 inpGetReverb(SYNTH_VOICE* svoice);
u16 inpGetPreAuxB(SYNTH_VOICE* svoice);
u16 inpGetPostAuxB(SYNTH_VOICE* svoice);
u16 inpGetTremolo(SYNTH_VOICE* svoice);
u16 inpGetAuxA(u8 studio, u8 index, u8 midi, u8 midiSet);
u16 inpGetAuxB(u8 studio, u8 index, u8 midi, u8 midiSet);
void inpInit(SYNTH_VOICE* svoice);
u8 inpTranslateExCtrl(u8 ctrl);
u16 inpGetExCtrl(SYNTH_VOICE* svoice, u8 ctrl);
void inpSetExCtrl(SYNTH_VOICE* svoice, u8 ctrl, s16 v);
extern u8 synthIdleWaitActive;

s32 hwInit(u32* frq, u16 numVoices, u32 flags);
void hwExit(void);
void dataInitStack(void);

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

void* sndBSearch(void* key, void* base, s32 count, u32 size, s32 (*cmp)(void* key, void* elem));

// synthdata.c
s32 dataInsertMacro(u16 id, void* data);
s32 dataRemoveMacro(u16 id);
s32 dataInsertKeymap(u16 id, void* data);
s32 dataRemoveKeymap(u16 id);
s32 dataInsertLayer(u16 id, void* data, u16 count);
s32 dataRemoveLayer(u16 id);
s32 dataInsertCurve(u16 id, void* data);
s32 dataRemoveCurve(u16 id);
s32 dataAddSampleReference(u16 id);
s32 dataRemoveSampleReference(u16 id);
struct SDIR_DATA;
u32 dataInsertSDir(struct SDIR_DATA* sdir, void* smp_data);
s32 dataInsertFX(u16 gid, struct FX_TAB* fx, u16 num);
s32 dataRemoveFX(u16 gid);

// seq.c, synth.c, snd3d.c, hardware.c
struct PAGE;
struct MIDISETUP;
struct SND_PLAYPARA;
u32 seqStartPlay(struct PAGE* norm, struct PAGE* drum, struct MIDISETUP* midiSetup, u32* song, struct SND_PLAYPARA* para,
                 u8 studio, u16 sgid);
void seqKillInstancesByGroupID(u16 gid);
void synthKillVoicesByMacroReferences(u16* ref);
void* hwTransAddr(void* samples);
void hwSyncSampleMem(void);

// s_data.c
u32 seqPlaySong(u16 sgid, u16 sid, void* arrfile, struct SND_PLAYPARA* para, u8 irq_call, u8 studio);
void dataInit(u32 smpBase, u32 smpLength);
void dataExit(void);
void seqInit(void);
void synthInit(u32 mixFrq, u32 numVoices);
void synthExit(void);
void streamInit(void);
void s3dInit(void);
void s3dExit(void);

u32 synthGetTicksPerSecond(SYNTH_VOICE* svoice);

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
extern u8 synthIsMono;
extern u8 synthHasSurround;
extern SYNTH_ITD synthITDDefault[4];
extern u8 synthAuxAMIDI[4];
extern u8 synthAuxAMIDISet[4];
extern u8 synthAuxBMIDI[4];
extern u8 synthAuxBMIDISet[4];
SND_VOICEID synthFXStart(u16 fid, u8 vol, u8 pan, u8 studio, u32 itd);
u32 synthFXSetCtrl(SND_VOICEID vid, u8 ctrl, u8 value);
u32 synthFXSetCtrl14(SND_VOICEID vid, u8 ctrl, u16 value);
u32 synthSendKeyOff(SND_VOICEID vid);
u32 synthStartSound(u16 id, u8 priority, u8 maxVoices, u8 key, u8 volume, u8 panning, u8 midi, u8 midiSet,
                      u8 section, u16 step, u16 trackId, u8 vGroup, s16 priorityOffset, u8 studio, u32 itd);
void synthSetBpm(u32 bpm, u8 seqId, u8 secIndex);
u32 synthIsFadeOutActive(u8 vGroup);
extern u8 synthTrackVolume[64];
void synthActivateStudio(u8 studio, u32 isMaster, u32 type);
void synthDeactivateStudio(u8 studio);
void synthAddStudioInput(u8 studio, SND_STUDIO_INPUT* in_desc);
void synthRemoveStudioInput(u8 studio, SND_STUDIO_INPUT* in_desc);
void synthVolume(u8 volume, u16 time, u8 vGroup, u8 seqMode, u32 seqId);
void synthSetMusicVolumeType(u8 vGroup, u8 type);
void synthKillAllVoices(u8 musiconly);
s32 voiceKillSound(u32 vid);
u32 vidGetInternalId(u32 vid);
void seqKillAllInstances(void);
void s3dKillAllEmitter(void);
void s3dKillEmitterByFXID(FX_TAB* fxTab, u32 num);
FX_TAB* dataGetFX(u16 fid);

// Defined in the .bss of another TU, probably synth.c: snd_synthapi.c addresses them without a pooled base.
extern s32 synthGlobalVariable[16];
extern SND_AUX_CALLBACK synthAuxACallback[4];
extern void* synthAuxAUser[4];
extern SND_AUX_CALLBACK synthAuxBCallback[4];
extern void* synthAuxBUser[4];

// hardware.c, hw_dspctrl.c
u32 hwGlobalActivity(void);
u32 hwIsActive(u32 v);
void hwOff(u32 v);
void hwDisableHRTF(void);
void hwActivateStudio(u8 studio, u32 isMaster, u32 type);
void hwDeactivateStudio(u8 studio);
u32 hwAddInput(u8 studio, SND_STUDIO_INPUT* in_desc);
u32 hwRemoveInput(u8 studio, SND_STUDIO_INPUT* in_desc);
void hwSetAUXProcessingCallbacks(u8 studio, SND_AUX_CALLBACK auxA, void* userA, SND_AUX_CALLBACK auxB, void* userB);
void hwSetPriority(u32 v, u32 prio);
void hwRelease(u32 v);
void hwBreak(u32 v);

// synthmacros.c, stream.c
void macMakeInactive(SYNTH_VOICE* svoice, s32 newState);
void streamKill(u32 voice);

// synthvoice.c
void vidInit(void);
VID_LIST* get_vidlist(u32 vid);
void vidRemoveVoiceReferences(SYNTH_VOICE* svoice);
u32 vidMakeRoot(SYNTH_VOICE* svoice);
u32 vidMakeNew(SYNTH_VOICE* svoice, u32 isMaster);
void voiceRemovePriority(SYNTH_VOICE* svoice);
void voiceSetPriority(SYNTH_VOICE* svoice, u8 prio);
u32 voiceAllocate(u8 priority, u8 maxVoices, u16 allocId, u8 fxFlag);
void voiceFree(SYNTH_VOICE* svoice);
void synthInitAllocationAids(void);
u32 voiceBlock(u8 prio);
void voiceUnblock(u32 voice);
void voiceKill(u32 vi);
u32 voiceIsLastStarted(SYNTH_VOICE* svoice);
void voiceSetLastStarted(SYNTH_VOICE* svoice);
void voiceResetLastStarted(SYNTH_VOICE* svoice);
void voiceInitLastStarted(void);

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
