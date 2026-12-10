#ifndef WR_WRRACESFX_H
#define WR_WRRACESFX_H

// Functions of wrRaceSfx.c, and the layered sfx groups that it plays.

#include <dolphin.h>
#include <wr/wrSoundQueue.h>

// Point of a piecewise curve.
typedef struct SfxCurvePoint {
    u32 x;         // 0x0
    u32 yAndMode;  // 0x4: low 28 bits = y, top 4 bits = interpolation of the segment that ends here
    u32 unk8;      // 0x8
} SfxCurvePoint;

typedef struct SfxCurve {
    u32 numPoints;         // 0x0
    SfxCurvePoint* points; // 0x4: in the .dgn file, an offset from the start of the data
} SfxCurve;

typedef struct SfxGroupLayer {
    s16 curVolume;       // 0x0
    s16 sfxId;           // 0x2
    u32 voice;           // 0x4: SND_ID_ERROR = none
    SfxCurve volumeCurve; // 0x8
    SfxCurve pitchCurve; // 0x10
} SfxGroupLayer;

typedef struct SfxGroupData { // the data copied from the .dgn file
    u32 numLayers; // 0x0
    SfxGroupLayer layers[1]; // 0x4
} SfxGroupData;

typedef struct SfxGroup {
    s32 state;       // 0x0: 0 active, 1 stopped, 2 restarted
    s32 volume;      // 0x4: 0..0x7F
    s32 pitchScale;  // 0x8: 0x2000 = 1.0
    s16 pan;         // 0xC
    s16 surroundPan; // 0xE
    u8 reverb;       // 0x10
    u8 masterVolume; // 0x11
    SfxGroupData data; // 0x14
} SfxGroup;

typedef struct DgnGroupDesc {
    char name[0x10]; // 0x0
    s32 unk10;
    s32 unk14;
    s32 unk18;
    s32 unk1C;
    s32 unk20;
    s32 unk24;
} DgnGroupDesc;

void InitRaceSoundGroups(void);
void SetupPitCrewSoundQueue(void);
void StopRaceSfxLoopGroups(void);
void ResumeRaceSfxLoopGroups(void);
void FreeRaceSoundGroups(void);
void ResetNearestRivalSfxParams(void);
SfxGroup* CreateDgnGroup(void* data, u32 size, char* name);
SfxGroup* LoadDgnGroup(DgnGroupDesc* desc);
void ResumeSfxLoopGroup(SfxGroup* group, u32 input);
void UpdateSfxLoopGroup(SfxGroup* group, u32 input);
void PlaySfxGroupOneShot(SfxGroup* group, u32 input);
void StopSfxLoopGroup(SfxGroup* group);
void RestartSfxLoopGroup(SfxGroup* group);
void FreeDgnGroup(SfxGroup* group);
void UpdateRaceSfx(void);

extern const CharacterVoices CharacterVoiceSfx[8];
extern const s32 CharacterNameVoices[8];
extern u8 PitCrewVoiceEnabledMaybe;
extern u32 DgnFilesSize;
extern u32 DgnFilesAramAddr;

#endif // WR_WRRACESFX_H
