#ifndef MUSYX_H
#define MUSYX_H

#include <dolphin/types.h>

#ifdef __cplusplus
extern "C" {
#endif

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

typedef struct SND_STUDIO_INPUT {
    u8 vol;
    u8 volA;
    u8 volB;
    u8 srcStudio;
} SND_STUDIO_INPUT;

typedef struct SND_FVECTOR {
    f32 x;
    f32 y;
    f32 z;
} SND_FVECTOR;

typedef struct SND_FMATRIX {
    f32 m[3][3];
    f32 t[3];
} SND_FMATRIX;

typedef struct SND_ROOM {
    struct SND_ROOM* next;
    struct SND_ROOM* prev;
    u32 flags;
    SND_FVECTOR pos;  // 0xC
    f32 distance;     // 0x18
    u8 studio;        // 0x1C
    void (*activateReverb)(u8 studio, void* para);
    void (*deActivateReverb)(u8 studio);
    void* user;
    u32 curMVol;      // 0x2C
} SND_ROOM;

typedef struct SND_DOOR {
    struct SND_DOOR* next;
    struct SND_DOOR* prev;
    SND_FVECTOR pos;
    f32 open;         // 0x14
    f32 dampen;
    u8 fxVol;         // 0x1C
    u8 destStudio;
    SND_ROOM* a;      // 0x20
    SND_ROOM* b;
    u32 flags;        // 0x28
    s16 filterCoef[4];
    SND_STUDIO_INPUT input;  // 0x34
} SND_DOOR;

#define SND_DOOR_A2B 0x00000000
#define SND_DOOR_B2A 0x00000001

typedef struct SND_LISTENER {
    struct SND_LISTENER* next;
    struct SND_LISTENER* prev;
    SND_ROOM* room;
    u32 flags;
    SND_FVECTOR pos;      // 0x10
    SND_FVECTOR dir;      // 0x1C
    SND_FVECTOR heading;
    SND_FVECTOR right;
    SND_FVECTOR up;
    SND_FMATRIX mat;      // 0x4C
    f32 surroundDisFront; // 0x7C
    f32 surroundDisBack;
    f32 soundSpeed;
    f32 vol;              // 0x88
} SND_LISTENER;

#define SND_LISTENER_DOPPLERFX 0x00000001

typedef struct SND_EMITTER {
    struct SND_EMITTER* next;
    struct SND_EMITTER* prev;
    SND_ROOM* room;
    SND_PARAMETER_INFO* paraInfo;
    u32 flags;        // 0x10
    SND_FVECTOR pos;
    SND_FVECTOR dir;  // 0x20
    f32 maxDis;       // 0x2C
    f32 maxVol;
    f32 minVol;
    f32 volPush;
    SND_VOICEID vid;  // 0x3C
    u32 group;
    SND_FXID fxid;    // 0x44
    u8 studio;
    u16 VolLevelCnt;  // 0x48
    f32 fade;
} SND_EMITTER; // 0x50

#define SND_EMITTER_CONTINOUS 0x00000001
#define SND_EMITTER_RESTARTABLE 0x00000002
#define SND_EMITTER_PAUSABLE 0x00000004
#define SND_EMITTER_DOPPLERFX 0x00000008
#define SND_EMITTER_ITD 0x00000010
#define SND_EMITTER_HARDSTART 0x00000020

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
void SndSeqSpeed(SND_SEQID seqId, u16 speed);
void SndSeqContinue(SND_SEQID seqId);
void SndSeqMute(SND_SEQID seqId, u32 mask1, u32 mask2);
void SndSeqVolume(u8 volume, u16 time, SND_SEQID seqId, u8 mode);
typedef struct SND_SEQVOLDEF {
    u8 track;
    u8 volGroup;
} SND_SEQVOLDEF;

typedef struct SND_PLAYPARA {
    u32 flags;
    u32 trackMute[2];
    u16 speed;
    struct {
        u16 time;
        u8 target;
    } volume;
    u8 numSeqVolDef;
    SND_SEQVOLDEF* seqVolDef;
    u8 numFaded;
    u8* faded;
} SND_PLAYPARA;

#define SND_PLAYPARA_DEFAULT 0
#define SND_PLAYPARA_TRACKMUTE 1
#define SND_PLAYPARA_SPEED 2
#define SND_PLAYPARA_VOLUME 4
#define SND_PLAYPARA_SEQVOLDEF 8
#define SND_PLAYPARA_PAUSE 0x10

typedef struct SND_CROSSFADE {
    SND_SEQID seqId1;  // 0x0
    u16 time1;         // 0x4
    SND_SEQID seqId2;  // 0x8
    u16 time2;         // 0xC
    void* arr2;        // 0x10
    SND_GROUPID gid2;  // 0x14
    u16 sid2;          // 0x16
    u8 vol2;           // 0x18
    u8 studio2;        // 0x19
    u32 trackMute2[2]; // 0x1C
    u16 speed2;        // 0x24
    u8 flags;          // 0x26
} SND_CROSSFADE; // size 0x28

#define SND_CROSSFADE_STOP 0
#define SND_CROSSFADE_PAUSE 1
#define SND_CROSSFADE_CONTINUE 2
#define SND_CROSSFADE_START 0
#define SND_CROSSFADE_SYNC 4
#define SND_CROSSFADE_PAUSENEW 8
#define SND_CROSSFADE_TRACKMUTE 16
#define SND_CROSSFADE_SPEED 32
#define SND_CROSSFADE_MUTE 64
#define SND_CROSSFADE_MUTENEW 128

u32 SndSeqPlayEx(u16 sgid, u16 sid, void* arrfile, SND_PLAYPARA* para, u8 studio);
SND_VOICEID SndFXStartParaInfo(SND_FXID fid, u8 vol, u8 pan, u8 studio, SND_PARAMETER_INFO* paraInfo);
SND_VOICEID SndFXCheck(SND_VOICEID vid);
u32 SndRemoveEmitter(SND_EMITTER* em);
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
typedef struct SND_ADPCMSTREAM_INFO {
    s16 coefTab[8][2];
} SND_ADPCMSTREAM_INFO;

u32 SndStreamAllocEx(u8 prio, void* buffer, u32 samples, u32 frq, u8 vol, u8 pan, u8 span, u8 auxa, u8 auxb, u8 studio,
                     u32 flags, u32 (*updateFunction)(void* buffer1, u32 len1, void* buffer2, u32 len2, u32 user),
                     u32 user, SND_ADPCMSTREAM_INFO* adpcmInfo);
u32 SndStreamAllocStereo(u8 prio, void* lBuffer, void* rBuffer, u32 samples, u32 frq, u8 vol, u8 pan, u8 span,
                         u8 auxa, u8 auxb, u8 studio, u32 flags,
                         u32 (*updateFunction)(void* buffer1, u32 len1, void* buffer2, u32 len2, u32 user),
                         u32 lUser, u32 rUser, SND_ADPCMSTREAM_INFO* adpcmInfoL, SND_ADPCMSTREAM_INFO* adpcmInfoR);
u32 SndStreamAllocLength(u32 num, u32 flags);
u32 SndStreamActivate(u32 stid);
void SndStreamDeactivate(u32 stid);
void SndStreamFree(u32 stid);
void SndStreamFrq(u32 stid, u32 frq);
void SndStreamMixParameter(u32 stid, u8 vol, u8 pan, u8 span, u8 fxvol);
s32 SndWriteFlag(u8 num, s32 value);

#ifdef __cplusplus
}
#endif

#endif // MUSYX_H
