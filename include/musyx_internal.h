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

// Partial: the fields that the MIDI controller code uses, at the offsets of this MusyX version.
// It is 4 bytes bigger than the 2.0 layout from 0x12? on (in the 2.0 layout midiDirtyFlags is at 0x214).
// TODO: fill the rest in when the synth TUs are decompiled.
typedef struct SYNTH_VOICE {
    u8 pad_0[0x90];
    u64 macStartTime; // 0x90
    u8 pad_98[0xA8 - 0x98];
    u8 timeUsedByInput; // 0xA8
    u8 pad_A9[0xF4 - 0xA9];
    u32 id; // 0xF4
    VID_LIST* vidList; // 0xF8
    u8 pad_FC[0x11F - 0xFC];
    u8 studio; // 0x11F
    u8 pad_120;
    u8 midi; // 0x121
    u8 midiSet; // 0x122
    u8 pad_123[0x133 - 0x123];
    u8 orgNote; // 0x133
    u8 pad_134[0x15C - 0x134];
    u32 orgVolume; // 0x15C
    u8 pad_160[0x1C0 - 0x160];
    SYNTH_LFO lfo[2]; // 0x1C0
    u8 lfoUsedByInput[2]; // 0x1D8
    u8 pbLowerKeyRange; // 0x1DA
    u8 pbUpperKeyRange; // 0x1DB
    u8 pad_1DC[0x218 - 0x1DC];
    u32 midiDirtyFlags; // 0x218
    CTRL_DEST inpVolume; // 0x21C
    CTRL_DEST inpPanning; // 0x240
    CTRL_DEST inpSurroundPanning; // 0x264
    CTRL_DEST inpPitchBend; // 0x288
    CTRL_DEST inpDoppler; // 0x2AC
    CTRL_DEST inpModulation; // 0x2D0
    CTRL_DEST inpPedal; // 0x2F4
    CTRL_DEST inpPortamento; // 0x318
    CTRL_DEST inpPreAuxA; // 0x33C
    CTRL_DEST inpReverb; // 0x360
    CTRL_DEST inpPreAuxB; // 0x384
    CTRL_DEST inpPostAuxB; // 0x3A8
    CTRL_DEST inpTremolo; // 0x3CC
    u8 pad_3F0[0x408 - 0x3F0];
} SYNTH_VOICE; // 0x408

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

s32 HwInit(u32* frq, u8 numVoices, u32 flags);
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
u32 DataInsertSDir(void* sdir, void* samples);
void DataInsertFX(u16 gid, void* fx, u16 num);
void DataRemoveFX(u16 gid);

// seq.c, synth.c, snd3d.c, hardware.c
u32 SeqStartPlay(void* norm, void* drum, void* midiSetup, void* arrfile, void* para, u8 studio, u16 sgid);
void SeqKillInstancesByGroupID(u16 gid);
void SynthKillVoicesByMacroReferences(void* macros);
void S3dKillEmitterByFXID(void* fx, u16 num);
void* HwTransAddr(void* samples);
void HwSyncSampleMem(void);

// s_data.c
u32 SeqPlaySong(u16 sgid, u16 sid, void* arrfile, void* para, u8 irq_call, u8 studio);
void DataInit(u32 smpBase, u32 smpLength);
void DataExit(void);
void SeqInit(void);
void SynthInit(u32 mixFrq, u8 numVoices);
void SynthExit(void);
void StreamInit(void);
void S3dInit(void);
void S3dExit(void);

u32 SynthGetTicksPerSecond(u32 voice);

typedef void (*SND_AUX_CALLBACK)(u8 reason, SND_AUX_INFO* info, void* user);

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
void SynthVolume(u8 volume, u16 time, u8 vGroup, u8 seqMode, u32 seqId);
void SynthSetMusicVolumeType(u8 vGroup, u8 type);
void SynthKillAllVoices(u32 musiconly);
void VoiceKillSound(u32 vid);
u32 VidGetInternalId(u32 vid);
void SeqKillAllInstances(void);
void S3dKillAllEmitter(void);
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
void HwAddInput(u8 studio, void* in_desc);
void HwRemoveInput(u8 studio, void* in_desc);
void HwSetAuxProcessingCallbacks(u8 studio, SND_AUX_CALLBACK auxA, void* userA, SND_AUX_CALLBACK auxB, void* userB);

void* salMalloc(u32 size);
void salFree(void* addr);

// creverb.c
void ReverbSTDCallback(s32* left, s32* right, s32* surround, _SND_REVSTD_WORK* rv);
s32 ReverbSTDCreate(_SND_REVSTD_WORK* rv, f32 coloration, f32 time, f32 mix, f32 damping, f32 preDelay);
s32 ReverbSTDModify(_SND_REVSTD_WORK* rv, f32 coloration, f32 time, f32 mix, f32 damping, f32 preDelay);

#endif
