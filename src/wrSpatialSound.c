#include <dolphin.h>
#include <math.h>
#include <wr/camera.h>
#include <wr/racecontext.h>
#include "placeholder.h"

// Positional (3D) sounds: emitters placed in the course by the per-course .ssl files,
// plus the volume/pan/pitch maths that places them around the player(s).

typedef struct SoundInstance {
    f32* emitterX; // 0x0
    f32* emitterZ; // 0x4
    f32* offsetX;  // 0x8, TODO: maybe the previous emitter position
    f32* offsetZ;  // 0xC
    f32 maxDist;   // 0x10 TODO: fabricated name
    f32 minDist;   // 0x14 TODO: fabricated name
    u16 pitch;     // 0x18
    u8 volume;     // 0x1A
    u8 counter;    // 0x1B
    u16 sfxId;     // 0x1C
    u32 voice;     // 0x20, -1 when not playing
    s32 flags;     // 0x24
} SoundInstance;

// One source in a loaded .ssl file
typedef struct SslSource {
    f32 x;       // 0x0 (an s32 in the file)
    f32 z;       // 0x4
    f32 maxDist; // 0x8
    f32 minDist; // 0xC
    s32 sfxId;   // 0x10
    s32 flags;   // 0x14
} SslSource;

typedef struct SslFile {
    s32 count;
    SslSource sources[1];
} SslFile;

typedef struct CourseSslEntry {
    char* name;
    SslFile* data;
} CourseSslEntry;

typedef struct SfxGroup SfxGroup;

// Per-racer sound state: 4 human slots and 1 for the nearest CPU racer
typedef struct RacerSfxState {
    char speedLevel; // 0x0: 16 * JetSki+0xD04 (speed)
    char prevSpeedLevel; // 0x1
    char landingLevel; // 0x2
    char landingCooldown; // 0x3: set to 10 frames
    char prevLandingLevel; // 0x4
    u8 impactCooldown; // 0x5: set to 7 frames
    char impactKind; // 0x6
    char prevImpactKind; // 0x7
    u8 crashSfxState; // 0x8
    u8 crashSfxTimer; // 0x9: set to 0x78
    char rank; // 0xA
    char prevRank; // 0xB
    u8 rankJingleCooldown; // 0xC
    char prevFlag_0xe; // 0xD
    char flag_0xe; // 0xE: JetSki+0xDDE != 0
    char flagRisingEdge_0xe; // 0xF
    u8 unk_0x10; // 0x10: championship, player 0 only
    u8 prevUnk_0x10; // 0x11
    s16 engineCrossfade; // 0x12: 0..0x7F, +-9 per frame
    f32 unk_0x14; // 0x14: 0..1, fades engineInput out above a threshold
    f32 impactVolume; // 0x18: 0..127
    f32 prevUnk_0xdac; // 0x1C: copy of JetSki+0xDAC
    f32 prevUnk_0xdb4; // 0x20: copy of JetSki+0xDB4
    f32 prevUnk_0xdb0; // 0x24: copy of JetSki+0xDB0
    f32 ambientZoneLevel; // 0x28
    s16 prevUnk_0x10a0; // 0x2C
    s16 prevUnk_0xee6; // 0x2E
    s32 unk_0x30; // 0x30: copy of JetSki+0xE74, 3 selects landingGroupAlt
    s32 champTimer_0x34; // 0x34: reset to 0x1C2
    s32 champTimer_0x38; // 0x38
    s32 prevCharState_0xdcc; // 0x3C
    f32 prevEngineInput; // 0x40
    f32 engineInput; // 0x44: 0..1, 0 when throttle is not held
    u32 countdownRevVoice; // 0x48: revving SFX during the start countdown, 0xFFFFFFFF = none
    u8 unk4C[0x50 - 0x4C];
    f32 prevUnk_0xcf0; // 0x50
    f32 prevVec_0x84[3]; // 0x54: copy of JetSki+0x84..0x8C
    f32 prevInput_0x90; // 0x60
    f32 input_0x90; // 0x64
    f32 prevInput_0x94; // 0x68
    f32 input_0x94; // 0x6C
    f32 rate_0x94; // 0x70
    f32 target_0x94; // 0x74
    f32 input_0x98; // 0x78
    f32 target_0x98; // 0x7C
    f32 unk_0x80; // 0x80
    s32 timer_0x84; // 0x84
    SfxGroup* engineGroup; // 0x88
    SfxGroup* engineGroupAlt; // 0x8C: humans only
    SfxGroup* loopGroup_0x90; // 0x90
    SfxGroup* loopGroup_0x94; // 0x94
    SfxGroup* loopGroup_0x98; // 0x98
    SfxGroup* landingGroup; // 0x9C: one-shot
    SfxGroup* landingGroupAlt; // 0xA0: one-shot, used when unk_0x30 == 3
} RacerSfxState;

// Fails to compile (negative array size) when the size is wrong
typedef char RacerSfxStateSizeCheck[sizeof(RacerSfxState) == 0xA4 ? 1 : -1];

#define SOUND_MAX_INSTANCES 25
#define SOUND_MAX_PLAYERS 4

// SoundInstance flags
#define SOUND_ALWAYS_ON 0x1       // not stopped when out of range
#define SOUND_IN_RANGE 0x2
#define SOUND_WAS_IN_RANGE 0x4
#define SOUND_NO_PITCH 0x8
#define SOUND_UNIQUE 0x10         // only one instance per sfx
#define SOUND_COUNT_LAPS 0x20
#define SOUND_FADE_OUT 0x40       // scaled by 1 - listener fade
#define SOUND_FADE_IN 0x80        // scaled by listener fade
#define SOUND_NO_PAN 0x100
#define SOUND_FULL_VOLUME 0x200
#define SOUND_COUNTER_WRAP 0x100000
#define SOUND_COUNTER_CLAMP 0x200000
#define SOUND_RANDOM_PITCH 0x400000
#define SOUND_RANDOM_COUNTER 0x800000
#define SOUND_USE_COUNTER 0x80000000

// .ssl file per course, filled in by InitSpatialSoundData. Only the first 10 entries are used.
CourseSslEntry CourseSslTable[13] = {
    { "dolphinSnds.ssl", NULL },
    { "beachSnds.ssl", NULL },
    { "bcbSnds.ssl", NULL },
    { "marineSnds.ssl", NULL },
    { "drakeSnds.ssl", NULL },
    { NULL, NULL },
    { "veniceSnds.ssl", NULL },
    { "southSnds.ssl", NULL },
    { "sinSnds.ssl", NULL },
};

static SoundInstance SoundInstances[SOUND_MAX_INSTANCES];
static SoundInstance* ActiveSoundInstances[SOUND_MAX_INSTANCES];
static s8 SoundVolumeCurve[128 + 4];
static s32 NumSoundInstances;
static f32 SoundZeroXZ[2] = { 0.0f, 0.0f };
static s32 SoundVolumeCurveBase = 10;

extern u8* SoundDefaultVolumes;

extern s16 NumHumanPlayers;
extern s32 NextGameState;
extern RaceContext RaceContexts[];
extern RacerSfxState RacerSfxStates[];

extern f32 log10f(f32 x);
extern f64 pow(f64 x, f64 y);
extern s32* LoadSndFile(char* name, void* buf, s32 flags);
extern s32 StartSfxWithVolume(u16 sfxId, u8 volume, s32 a, s32 b);
extern void SndFXCtrl(u32 voice, u32 ctrl, u8 value);
extern void SndFXCtrl14(u32 voice, u32 ctrl, s32 value);
extern void SndFXKeyOff(u32 voice);
extern u32 SndFXCheck(u32 voice);

void InitSpatialSoundData(void) {
    CourseSslEntry* entry;
    s32 i;
    s32 j;
    s32 buf[3];
    PAD_STACK(0x1C);

    SoundVolumeCurve[0] = 0;
    for (i = 1; i < 128; i++) {
        SoundVolumeCurve[i] =
            (f32)(127.0 - 127.0 * pow(SoundVolumeCurveBase, (20.0f * log10f((f32)((127 - i) * (127 - i)) / 16129.0f)) / 20.0f));
    }

    for (i = 0; i < 10; i++) {
        entry = &CourseSslTable[i];
        if (entry->name != NULL) {
            entry->data = (SslFile*)LoadSndFile(entry->name, buf, 0);
            if (entry->data != NULL) {
                for (j = 0; j < entry->data->count; j++) {
                    SslSource* src = &entry->data->sources[j];
                    // positions are stored as integers
                    entry->data->sources[j].x = (f32)*(s32*)&src->x / 65536.0f;
                    entry->data->sources[j].z = (f32)*(s32*)&src->z / 65536.0f;
                    entry->data->sources[j].maxDist = (f32)*(s32*)&src->maxDist / 65536.0f;
                    entry->data->sources[j].minDist = (f32)*(s32*)&src->minDist / 65536.0f;
                }
            }
        }
    }
}

void SoundStackPushAtPosition(f32 maxDist, f32 minDist, f32* emitterX, f32* emitterZ, f32* offsetX, f32* offsetZ, u16 sfxId, u32 flags);

void InitCourseSoundInstances(s32 courseId) {
    s32 i;
    SslFile* file;

    NumSoundInstances = 0;
    memset(SoundInstances, 0, sizeof(SoundInstances));
    memset(ActiveSoundInstances, 0, sizeof(ActiveSoundInstances));
    if (courseId >= 10) {
        courseId = 0;
    }
    if (CourseSslTable[courseId].data != NULL) {
        file = CourseSslTable[courseId].data;
        for (i = 0; i < file->count; i++) {
            SslSource* src = &file->sources[i];
            SoundStackPushAtPosition(src->maxDist, src->minDist, &src->x, &src->z, &SoundZeroXZ[0], &SoundZeroXZ[1], src->sfxId, src->flags);
        }
    }
}

static SoundInstance* FindFreeSoundInstance(void) {
    s32 i;

    for (i = 0; i < SOUND_MAX_INSTANCES; i++) {
        if (SoundInstances[i].emitterX == NULL) {
            return &SoundInstances[i];
        }
    }
    return NULL;
}

void SoundStackPushAtPosition(f32 maxDist, f32 minDist, f32* emitterX, f32* emitterZ, f32* offsetX, f32* offsetZ, u16 sfxId, u32 flags) {
    SoundInstance* inst;
    s32 i;
    u32 n;

    if (NumSoundInstances >= SOUND_MAX_INSTANCES) {
        return;
    }
    if (flags & SOUND_UNIQUE) {
        for (i = 0; i < NumSoundInstances; i++) {
            if (sfxId == ActiveSoundInstances[i]->sfxId) {
                return;
            }
        }
    }
    inst = FindFreeSoundInstance();
    if (inst == NULL) {
        return;
    }
    ActiveSoundInstances[NumSoundInstances++] = inst;
    inst->emitterX = emitterX;
    inst->emitterZ = emitterZ;
    inst->offsetX = offsetX;
    inst->offsetZ = offsetZ;
    inst->maxDist = maxDist;
    inst->minDist = minDist;
    inst->volume = SoundDefaultVolumes[sfxId * 2];
    inst->counter = 0;
    inst->sfxId = sfxId;
    inst->voice = -1;
    inst->flags = flags;
    inst->pitch = 0x2000;
    if (inst->flags & SOUND_RANDOM_COUNTER) {
        n = (inst->flags >> 24) & 0x7F;
        if (n != 0) {
            n = ((rand() >> 8) % n) + 1;
        }
        inst->flags &= 0x80FFFFFF;
        inst->flags |= n << 24;
    }
    if (NumHumanPlayers > 1) {
        inst->volume = inst->volume * 5 / 6;
        inst->flags |= SOUND_NO_PITCH | SOUND_NO_PAN;
    }
}

void UpdateSoundSpatialization(SoundInstance* inst, Camera* listener, f32* delta, f32 distSq, f32 fade) {
    f32 dx;
    f32 dz;
    f32 dist;
    f32 oldDist;
    f32 shift;
    f32 vol;
    f32 pitchScale;
    f32 dot;
    f32 side;
    u8 rearPan;
    u8 pan;

    dx = listener->camPosDelta.x - *inst->offsetX;
    dz = listener->camPosDelta.z - *inst->offsetZ;
    dist = sqrtf(distSq);
    oldDist = sqrtf((delta[0] + dx) * (delta[0] + dx) + (delta[1] + dz) * (delta[1] + dz));
    shift = dist - oldDist;
    if (shift > 300.0f) {
        shift = 300.0f;
    }
    pitchScale = 0.1f + 1.0f / (1.0f - shift / 400.0f);
    if (dist < inst->minDist) {
        vol = 127.0f;
    } else {
        vol = 127.0f - (127.0f * (dist - inst->minDist)) / (inst->maxDist - inst->minDist);
    }
    if (vol < 0.0f) {
        vol = 0.0f;
    }
    if (dist == 0.0f) {
        pan = 0x40;
        rearPan = 0;
    } else {
        side = 1.0f / dist * (listener->field14_0x74 * delta[0] - listener->field13_0x70 * delta[1]);
        dot = 1.0f / dist * (listener->field14_0x74 * delta[1] + listener->field13_0x70 * delta[0]);
        if (dot < 0.0f) {
            rearPan = (s32)(0.5f + 127.0f * -dot);
        } else {
            rearPan = 0;
        }
        pan = 0x7F - (s32)(0.5f + 63.5f * (1.0f + side));
    }
    if (inst->flags & SOUND_FADE_OUT) {
        vol *= 1.0f - fade;
    } else if (inst->flags & SOUND_FADE_IN) {
        vol *= fade;
    }
    if (vol > 127.0f) {
        vol = 127.0f;
    }
    if (!(inst->flags & SOUND_FULL_VOLUME)) {
        SndFXCtrl(inst->voice, 7, SoundVolumeCurve[(u8)(s32)vol]);
    } else {
        SndFXCtrl(inst->voice, 7, 0x7F);
    }
    if (!(inst->flags & SOUND_NO_PITCH)) {
        SndFXCtrl14(inst->voice, 0x84, (s32)(pitchScale * (f32)inst->pitch));
    }
    if (!(inst->flags & SOUND_NO_PAN)) {
        SndFXCtrl(inst->voice, 10, pan);
        SndFXCtrl(inst->voice, 0x83, rearPan);
    }
}

void UpdatePositionalSounds(Camera* players) {
    Camera* listener;
    s32 i;
    s32 n;
    SoundInstance* inst;
    int j;
    s32 best;
    f32 bestDistSq;
    f32 bestDx;
    f32 bestDz;
    f32 distSq;
    f32 fade;
    f32 delta[2];
    f32 r;
    PAD_STACK(8);

    n = NumSoundInstances;
    if (NextGameState == 9) {
        return;
    }
    for (i = 0; i < n; i++) {
        inst = ActiveSoundInstances[i];
        if (NumHumanPlayers == 1) {
            listener = players;
            delta[0] = *inst->emitterX - players->camPos.x;
            delta[1] = *inst->emitterZ - players->camPos.z;
            fade = RacerSfxStates[0].ambientZoneLevel;
            distSq = delta[0] * delta[0] + delta[1] * delta[1];
        } else {
            // nearest player
            bestDistSq = 1e30f;
            best = -1;
            for (j = 0; j < NumHumanPlayers; j++) {
                delta[0] = *inst->emitterX - players[j].camPos.x;
                delta[1] = *inst->emitterZ - players[j].camPos.z;
                distSq = delta[0] * delta[0] + delta[1] * delta[1];
                if (distSq < bestDistSq) {
                    bestDistSq = distSq;
                    best = j;
                    bestDx = delta[0];
                    bestDz = delta[1];
                }
            }
            if (best < 0) {
                continue;
            }
            delta[0] = bestDx;
            delta[1] = bestDz;
            distSq = bestDistSq;
            fade = RacerSfxStates[best].ambientZoneLevel;
            listener = &players[best];
        }

        inst->flags = (inst->flags & ~SOUND_WAS_IN_RANGE) | ((inst->flags << 1) & SOUND_WAS_IN_RANGE);
        r = inst->maxDist;
        if (distSq >= r * r) {
            inst->flags &= ~SOUND_IN_RANGE;
            if (!(inst->flags & SOUND_ALWAYS_ON)) {
                if (!(inst->flags & SOUND_USE_COUNTER) && inst->voice != -1) {
                    SndFXKeyOff(inst->voice);
                    inst->voice = -1;
                }
                continue;
            }
        } else {
            inst->flags |= SOUND_IN_RANGE;
        }

        if ((inst->flags & (SOUND_IN_RANGE | SOUND_WAS_IN_RANGE)) == SOUND_IN_RANGE) {
            inst->counter++;
        }
        if (inst->flags & SOUND_COUNT_LAPS) {
            inst->counter = RaceContexts[0].currentLap;
        }
        if (inst->flags & SOUND_USE_COUNTER) {
            s32 max = (inst->flags >> 24) & 0x7F;
            if (inst->flags & SOUND_COUNTER_WRAP) {
                inst->counter = inst->counter % (max + 1);
            } else if ((inst->flags & SOUND_COUNTER_CLAMP) && inst->counter > max) {
                inst->counter = max;
            }
            if (inst->counter != max) {
                continue;
            }
        }

        if (inst->voice == -1 && (!(inst->flags & SOUND_USE_COUNTER) || inst->counter == ((inst->flags >> 24) & 0x7F))) {
            inst->voice = StartSfxWithVolume(inst->sfxId, inst->volume, 0, 0x40);
            if (inst->flags & SOUND_RANDOM_PITCH) {
                u32 p = (inst->flags >> 12) & 0xFF;
                if (p > 0x7F) {
                    inst->pitch = ((rand() % (p - 0x7F)) << 6) + 0x2000;
                } else if (p != 0) {
                    inst->pitch = 0x2000 - ((rand() % p) << 6);
                }
            }
        }
        if (inst->voice != -1) {
            UpdateSoundSpatialization(inst, listener, delta, distSq, fade);
            if ((inst->flags & (SOUND_USE_COUNTER | SOUND_ALWAYS_ON)) && SndFXCheck(inst->voice) == 0xFFFFFFFF) {
                // one-shot finished: free the instance and close the gap in the list
                memset(inst, 0, sizeof(SoundInstance));
                for (j = 0; j < NumSoundInstances; j++) {
                    if (ActiveSoundInstances[j] == inst) {
                        break;
                    }
                }
                for (j = j + 1; j < NumSoundInstances; j++) {
                    ActiveSoundInstances[j - 1] = ActiveSoundInstances[j];
                }
                if (NumSoundInstances != 0) {
                    NumSoundInstances--;
                }
                i--;
                n--;
            }
        }
    }
}

void StopLoopingPositionalSounds(void) {
    s32 i;
    SoundInstance* inst;

    for (i = 0; i < NumSoundInstances; i++) {
        inst = ActiveSoundInstances[i];
        if (inst->voice != -1 && !(inst->flags & SOUND_ALWAYS_ON)) {
            SndFXKeyOff(inst->voice);
            inst->voice = -1;
        }
    }
}

void StopAndClearSoundInstances(void) {
    s32 i;
    SoundInstance* inst;

    for (i = 0; i < NumSoundInstances; i++) {
        inst = ActiveSoundInstances[i];
        if (inst->voice != -1) {
            SndFXKeyOff(inst->voice);
            inst->voice = -1;
        }
    }
    NumSoundInstances = 0;
    memset(SoundInstances, 0, sizeof(SoundInstances));
}
