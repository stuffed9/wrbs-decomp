#ifndef MUSYX_H
#define MUSYX_H

#include <dolphin/types.h>

// Types from MusyX SDK 1.5's musyx.h (refs/MusyX/MusyXSDK_1.5/include).
// The game's MusyX is a little older than 1.5.
// MusyX's bool is unsigned long, so its BOOLs are u32 here.
// TODO: the real API names are lowercase (sndInit, sndFXStartParaInfo...); our symbols.txt has them capitalized.

typedef u32 SND_SEQID;
typedef u32 SND_VOICEID;
typedef u16 SND_GROUPID;
typedef u16 SND_FXID;

typedef enum {
    SND_OUTPUTMODE_MONO = 0,
    SND_OUTPUTMODE_STEREO,
    SND_OUTPUTMODE_SURROUND
} SND_OUTPUTMODE;

typedef struct SND_HOOKS {
    void* (*malloc)(u32 size);
    void (*free)(void* addr);
} SND_HOOKS;

typedef struct SND_PARAMETER {
    u8 ctrl;
    union _paraData {
        u8 value7;
        u16 value14;
    } paraData;
} SND_PARAMETER;

typedef struct SND_PARAMETER_INFO {
    u8 numPara;
    SND_PARAMETER* paraArray;
} SND_PARAMETER_INFO;

typedef struct SND_AUX_INFO {
    union SND_AUX_DATA {
        struct SND_AUX_BUFFERUPDATE {
            s32* left;
            s32* right;
            s32* surround;
        } bufferUpdate;
        struct SND_AUX_PARAMETERUPDATE {
            u16 para[4];
        } parameterUpdate;
    } data;
} SND_AUX_INFO;

typedef struct _SND_REVSTD_DELAYLINE {
    s32 inPoint;
    s32 outPoint;
    s32 length;
    f32* inputs;
    f32 lastOutput;
} _SND_REVSTD_DELAYLINE;

typedef struct _SND_REVSTD_WORK {
    _SND_REVSTD_DELAYLINE AP[6];
    _SND_REVSTD_DELAYLINE C[6];
    f32 allPassCoeff;
    f32 combCoef[6];
    f32 lpLastout[3];
    f32 level;
    f32 damping;
    s32 preDelayTime;
    f32* preDelayLine[3];
    f32* preDelayPtr[3];
} _SND_REVSTD_WORK;

typedef struct SND_AUX_REVERBSTD {
    _SND_REVSTD_WORK rv;
    u8 tempDisableFX;
    f32 coloration;
    f32 mix;
    f32 time;
    f32 damping;
    f32 preDelay;
} SND_AUX_REVERBSTD;

typedef struct _SND_CHORUS_SRCINFO {
    s32* dest;
    s32* smpBase;
    s32* old;
    u32 posLo;
    u32 posHi;
    u32 pitchLo;
    u32 pitchHi;
    u32 trigger;
    u32 target;
} _SND_CHORUS_SRCINFO;

typedef struct _SND_CHORUS_WORK {
    s32* lastLeft[3];
    s32* lastRight[3];
    s32* lastSur[3];
    u8 currentLast;
    s32 oldLeft[4];
    s32 oldRight[4];
    s32 oldSur[4];
    u32 currentPosLo;
    u32 currentPosHi;
    s32 pitchOffset;
    u32 pitchOffsetPeriodCount;
    u32 pitchOffsetPeriod;
    _SND_CHORUS_SRCINFO src;
} _SND_CHORUS_WORK;

typedef struct SND_AUX_CHORUS {
    _SND_CHORUS_WORK work;
    u32 baseDelay;
    u32 variation;
    u32 period;
} SND_AUX_CHORUS;

s32 SndInit(u8 voices, u8 music, u8 sfx, u32 flags, u32 aramSize);
void SndSetHooks(SND_HOOKS* hooks);
u32 SndIsIdle(void);
void SndVolume(u8 volume, u16 time, u8 volGroup);
void SndMasterVolume(u8 volume, u16 time, u8 music, u8 fx);
void SndOutputMode(SND_OUTPUTMODE mode);
void SndSilence(void);
u32 SndPushGroup(void* prj_data, SND_GROUPID gid, void* samples, void* sampdir, void* pool);
u32 SndPopGroup(void);
void SndSeqStop(SND_SEQID seqId);
u32 SndSeqGetValid(SND_SEQID seqId);
SND_VOICEID SndFXStartParaInfo(SND_FXID fid, u8 vol, u8 pan, u8 studio, SND_PARAMETER_INFO* paraInfo);
SND_VOICEID SndFXCheck(SND_VOICEID vid);
u32 SndFXKeyOff(SND_VOICEID vid);
u32 SndFXCtrl(SND_VOICEID vid, u8 ctrl, u8 value);
u32 SndFXCtrl14(SND_VOICEID vid, u8 ctrl, u16 value);
u32 SndFXAssignVolGroup2FXId(SND_FXID fid, u8 vGroup);
void SndSetAuxProcessingCallbacks(u8 studio, void (*auxA)(u8 reason, SND_AUX_INFO* info, void* user), void* userA,
                                  u8 midiA, SND_SEQID seqIDA, void (*auxB)(u8 reason, SND_AUX_INFO* info, void* user),
                                  void* userB, u8 midiB, SND_SEQID seqIDB);
void SndAuxCallbackReverbSTD(u8 reason, SND_AUX_INFO* info, void* user);
void SndAuxCallbackPrepareReverbSTD(SND_AUX_REVERBSTD* rev);
u32 SndAuxCallbackUpdateSettingsReverbSTD(SND_AUX_REVERBSTD* rev);
void SndAuxCallbackChorus(u8 reason, SND_AUX_INFO* info, void* user);
u32 SndAuxCallbackPrepareChorus(SND_AUX_CHORUS* ch);

void SndQuit(void);
s32 SndReadFlag(u8 num);
BOOL SndStreamActivate(u32 stid);
void SndStreamDeactivate(u32 stid);
void SndStreamFree(u32 stid);
void SndStreamFrq(u32 stid, u32 frq);
void SndStreamMixParameter(u32 stid, u8 vol, u8 pan, u8 span, u8 fxvol);
s32 SndWriteFlag(u8 num, s32 value);

#endif // MUSYX_H
