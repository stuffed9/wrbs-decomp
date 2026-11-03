#include <dolphin.h>
#include <math.h>
#include "placeholder.h"
#include <wr/jetski.h>

// The water as the jetskis see it: the water level that changes between laps, and the buoyancy force
// on each hull point.

#define NUM_COURSES 10
#define NUM_WEATHERS 21

// Which forces apply, per course and weather (not super sure about this)
typedef struct HullBuoyancyParams {
    s32 buoyancyMode;           // 0x0, 0: surface normal from the 64-unit wave grid; 1: from samples 16 units apart, with the extra forces
    s32 waveSlopeScale;         // 0x4, divides the horizontal part of the normal
    s32 horizontalForceScale;   // 0x8
    s32 verticalForceScale;     // 0xC
    s32 speedForceFadeStart;    // 0x10
    s32 speedForceFadeEnd;      // 0x14
    s32 verticalEffectScale;    // 0x18
    s32 verticalEffectSpeedMin; // 0x1C
    s32 verticalEffectSpeedMax; // 0x20
    s32 waveBounceAmplitude;    // 0x24
    s32 waveBounceDuration;     // 0x28
} HullBuoyancyParams;

extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 NumHumanPlayers;
extern s32 NextGameState;
extern s8 CurrentLapIdxMaybe;
extern JetSki JetSkis[];
extern f32 SinTable[];

// Set by GetWaveHeightAt, next to the height that it returns
extern s32 WaveZoneAndWakeHeightMaybe;
extern s32 JetSkiWakeHeightMaybe;
extern s32 BaseWaveHeightMaybe;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);

extern HullBuoyancyParams lbl_8016B1D4[NUM_COURSES][NUM_WEATHERS];

void WaveGenInit(s16 course, s16 weather);
void InitOceanWaves(void);
void WavePatchInit(s32 player);
void SetWavePatchPlayerPosMaybe(s32 player, f32 x, f32 z, f32 dirX, f32 dirZ);
void UpdateOceanRippleSim(void);
void UpdateWaveZones(void);
void UpdateWavePatches(void);

HullBuoyancyParams RewardStateHullBuoyancyParams = {1, 64, 24, 8, 0, 16, 5, 5, 15, 15, 5};

// Vertical push from the wave zone: strength, speed range, zone range with its ramps
s32 lbl_80690AC0 = 10;
s32 lbl_80690AC4 = 3;
s32 lbl_80690AC8 = 8;
s32 lbl_80690ACC = 1;
s32 lbl_80690AD0 = 3;
s32 lbl_80690AD4 = 7;
s32 lbl_80690AD8 = 9;

extern s16 WaterLevelPerLap[];

static s32 WaveBouncePhase[8];
f32 HullBuoyancyForceTotal[8];
s32 WaveBounceFramesLeft[8];
s16 WaterLevelPerLap[3];

s16 CurrentWaterLevel;
HullBuoyancyParams* CurrentHullBuoyancyParams;
s32 RGN_state;
s8 WaterLevelTick;

// TODO: the original loads NumHumanPlayers into r4 in the first loop, ours into r0.
void InitWaterAndWaves(void) {
    s32 i;

    WaveGenInit(CourseId, WeatherIndex);
    InitOceanWaves();
    for (i = 0; i < NumHumanPlayers; i++) {
        WavePatchInit(i);
    }
    for (i = 0; i < 4; i++) {
        HullBuoyancyForceTotal[i] = 0.0f;
    }
    WaterLevelTick = 0;
    for (i = 0; i < 8; i++) {
        WaveBounceFramesLeft[i] = 0;
        WaveBouncePhase[i] = 0;
    }
    RGN_state = 1234567;
    if (CourseId >= NUM_COURSES || WeatherIndex >= NUM_WEATHERS) {
        CurrentHullBuoyancyParams = NULL;
    } else {
        CurrentHullBuoyancyParams = &lbl_8016B1D4[CourseId][WeatherIndex];
    }
    if (NextGameState == 10) {
        CurrentHullBuoyancyParams = &RewardStateHullBuoyancyParams;
    }
}

void UpdateWaterAndWaves(void) {
    s16 i;

    WaterLevelTick = (WaterLevelTick + 1) % 3;
    if (WaterLevelTick != 0) {
        if (CurrentLapIdxMaybe == 1) {
            if (WaterLevelPerLap[0] < WaterLevelPerLap[1]) {
                if (CurrentWaterLevel < WaterLevelPerLap[1]) {
                    CurrentWaterLevel++;
                }
            } else if (WaterLevelPerLap[0] > WaterLevelPerLap[1]) {
                if (CurrentWaterLevel > WaterLevelPerLap[1]) {
                    CurrentWaterLevel--;
                }
            }
        } else if (CurrentLapIdxMaybe == 2) {
            if (WaterLevelPerLap[1] < WaterLevelPerLap[2]) {
                if (CurrentWaterLevel < WaterLevelPerLap[2]) {
                    CurrentWaterLevel++;
                }
            } else if (WaterLevelPerLap[1] > WaterLevelPerLap[2]) {
                if (CurrentWaterLevel > WaterLevelPerLap[2]) {
                    CurrentWaterLevel--;
                }
            }
        }
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        f32 dirX = JetSkis[i].forwardDir.x;
        f32 dirZ = JetSkis[i].forwardDir.z;
        f32 x = JetSkis[i].position.x;
        f32 z = JetSkis[i].position.z;
        f32 len = sqrtf(dirX * dirX + dirZ * dirZ);

        if (len > 0.01f) {
            dirX /= len;
            dirZ /= len;
        }
        SetWavePatchPlayerPosMaybe(i, x, z, dirX, dirZ);
    }
    UpdateOceanRippleSim();
    UpdateWaveZones();
    UpdateWavePatches();
}

// Sideways velocity along the jetski's heading is kept, the rest is damped
// TODO not sure if fakematch
#define DAMP_POINT_VEL(p)                                                                   \
    {                                                                                       \
        along = (p)->vel.x * dirX + (p)->vel.z * dirZ;                                      \
        (p)->vel.x = keel * (along * dirX) + jetSki->lateralVelocityRetention * (p)->vel.x; \
        (p)->vel.y *= jetSki->verticalVelocityRetention;                                    \
        (p)->vel.z = keel * (along * dirZ) + jetSki->lateralVelocityRetention * (p)->vel.z; \
    }

// TODO: only the registers of the first lines differ: ours copies lenSq for sqrtf (fmr), the original does not.
void ApplySubmergedHullKeelDamping(JetSki* jetSki) {
    f32 dirX;
    f32 dirZ;
    f32 keel;
    f32 lenSq;
    f32 along;
    HullPoint* a;
    HullPoint* b;

    keel = 1.0f - jetSki->lateralVelocityRetention;
    lenSq = jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.z * jetSki->forwardDir.z;
    if (lenSq == 0.0f) {
        dirX = dirZ = 0.0f;
    } else {
        f32 inv = 1.0f / sqrtf(lenSq);
        dirX = inv * jetSki->forwardDir.x;
        dirZ = inv * jetSki->forwardDir.z;
    }

    a = &jetSki->hullPointsPtr[1];
    if (a->flags & 1) {
        DAMP_POINT_VEL(a);
    }
    a = &jetSki->hullPointsPtr[4];
    if (a->flags & 1) {
        DAMP_POINT_VEL(a);
    }
    a = &jetSki->hullPointsPtr[8];
    if (a->flags & 1) {
        DAMP_POINT_VEL(a);
    }
    a = &jetSki->hullPointsPtr[11];
    if (a->flags & 1) {
        DAMP_POINT_VEL(a);
    }
    a = &jetSki->hullPointsPtr[3];
    b = &jetSki->hullPointsPtr[5];
    if ((a->flags | b->flags) & 1) {
        DAMP_POINT_VEL(a);
        DAMP_POINT_VEL(b);
    }
    a = &jetSki->hullPointsPtr[6];
    b = &jetSki->hullPointsPtr[7];
    if ((a->flags | b->flags) & 1) {
        DAMP_POINT_VEL(a);
        DAMP_POINT_VEL(b);
    }
    a = &jetSki->hullPointsPtr[9];
    b = &jetSki->hullPointsPtr[10];
    if ((a->flags | b->flags) & 1) {
        DAMP_POINT_VEL(a);
        DAMP_POINT_VEL(b);
    }
    a = &jetSki->hullPointsPtr[0];
    b = &jetSki->hullPointsPtr[2];
    if ((a->flags | b->flags) & 1) {
        a->vel.y *= jetSki->verticalVelocityRetention;
        b->vel.y *= jetSki->verticalVelocityRetention;
    }
}

// TODO: float registers and the loop preheader order differ. The fade check is `bge; b` in the original,
// which only comes out with a `k = k;` in an empty branch.
void ApplyHullBuoyancy(JetSki* jetSki, u16 isCpuControlled, s32 player, f32 heightOffset) {
    s32 slopeScale;
    HullPoint* p;
    s32 vScale;
    s32 hScale;
    s32 effectMax;
    s32 effectMin;
    s32 fadeEnd;
    s32 mode = 0;
    s32 bounce = 0;
    s32 bounceAmp;
    s32 bounceDuration;
    s32 fadeStart;
    s32 effectScale;
    HullBuoyancyParams* params;
    s32 i;
    s32 x;
    s32 y;
    s32 z;
    s32 h;
    s32 zone;
    s32 gridX;
    s32 gridZ;
    s32 h00;
    f32 forceCap;
    f32 wake;
    f32 wakeX;
    f32 wakeZ;
    f32 base;
    f32 baseX;
    f32 baseZ;
    f32 hx;
    f32 nx;
    f32 ny;
    f32 nz;
    f32 len;
    f32 force;
    f32 k;
    f32 push;
    PAD_STACK(4);

    params = CurrentHullBuoyancyParams;
    if (params != NULL) {
        mode = params->buoyancyMode;
        slopeScale = params->waveSlopeScale;
        hScale = params->horizontalForceScale;
        vScale = params->verticalForceScale;
        fadeStart = params->speedForceFadeStart;
        fadeEnd = params->speedForceFadeEnd;
        effectScale = params->verticalEffectScale;
        effectMin = params->verticalEffectSpeedMin;
        effectMax = params->verticalEffectSpeedMax;
        bounceAmp = params->waveBounceAmplitude;
        bounceDuration = params->waveBounceDuration;
    }

    if (isCpuControlled == 0 && bounceAmp > 0) {
        RGN_state = RGN_state * 0x41C64E6D + 0x3039;
        WaveBouncePhase[player] += 10.0f * jetSki->hullSubstepSpeed;
        WaveBouncePhase[player] %= 0x3000;
        if (WaveBouncePhase[player] < 0x800) {
            for (i = jetSki->lastHullPointIdx; i >= 0; i--) {
                if (jetSki->hullPointsPtr[i].flags & 1) {
                    break;
                }
            }
            if (i >= 0) {
                GetWaveHeightAt(jetSki->hullPointsPtr->pos.x, jetSki->hullPointsPtr->pos.z);
                if (WaveZoneAndWakeHeightMaybe > -30 && WaveZoneAndWakeHeightMaybe < 30) {
                    bounce = jetSki->hullSubstepSpeed * (bounceAmp * SinTable[WaveBouncePhase[player] & 0xFFF]) / 10.0f;
                    WaveBounceFramesLeft[player] = bounceDuration * 4;
                }
            }
        }
        WaveBounceFramesLeft[player]--;
    }

    forceCap = jetSki->buoyancyForceScale * (jetSki->buoyancyForceCapScaleMaybe * jetSki->maxConstraintLen);
    for (p = &jetSki->hullPointsPtr[jetSki->lastHullPointIdx]; p >= jetSki->hullPointsPtr; p--) {
        if (mode > 0) {
            x = p->pos.x;
            z = p->pos.z;
            y = p->pos.y - heightOffset;
            h = bounce + GetWaveHeightAt(x, z);
            wake = JetSkiWakeHeightMaybe;
            base = BaseWaveHeightMaybe;
            zone = WaveZoneAndWakeHeightMaybe;
            if (h < y) {
                p->flags &= 0xFFFE;
                continue;
            }
            p->flags |= 1;

            hx = bounce + GetWaveHeightAt(x + 16, z);
            wakeX = JetSkiWakeHeightMaybe;
            baseX = BaseWaveHeightMaybe;
            nz = bounce + GetWaveHeightAt(x, z + 16);
            wakeZ = JetSkiWakeHeightMaybe;
            baseZ = BaseWaveHeightMaybe;

            nx = h - hx;
            ny = 16.0f;
            nz = h - nz;
            len = 1.0f / sqrtf(nx * nx + ny * ny + nz * nz);
            nx *= len;
            ny *= len;
            nz *= len;

            force = -1.0f * ((nx * x + ny * y + nz * z) - (nx * x + ny * h + nz * z));
            force *= jetSki->buoyancyForceScale;
            if (force > forceCap) {
                force = forceCap;
            }
            if (isCpuControlled == 0 && force > 0.2f) {
                HullBuoyancyForceTotal[player] += force - 0.2f;
            }
            nx /= slopeScale;
            nz /= slopeScale;
            if (isCpuControlled != 0) {
                p->vel.x += 4.0f * (force * nx);
                p->vel.y += 4.0f * (force * ny);
                p->vel.z += 4.0f * (force * nz);
            } else {
                p->vel.x += force * nx;
                p->vel.y += force * ny;
                p->vel.z += force * nz;
            }
            if (isCpuControlled == 0 && jetSki->buoyancyForceScale > 0.01f) {
                if (lbl_80690ACC < zone && zone < lbl_80690AD8) {
                    k = lbl_80690AC0 / 32.0f;
                    if (zone < lbl_80690AD0) {
                        k = k * (zone - lbl_80690ACC) / (lbl_80690AD0 - lbl_80690ACC);
                    } else if (lbl_80690AD4 < zone) {
                        k = k * (lbl_80690AD8 - zone) / (lbl_80690AD8 - lbl_80690AD4);
                    }
                    if (jetSki->hullSubstepSpeed > lbl_80690AC4) {
                        if (jetSki->hullSubstepSpeed < lbl_80690AC8) {
                            k = k * (jetSki->hullSubstepSpeed - lbl_80690AC4) / (lbl_80690AC8 - lbl_80690AC4);
                        }
                        p->vel.y += k;
                    }
                }

                if (jetSki->hullSubstepSpeed < fadeEnd) {
                    s32 wakeI = wake;
                    f32 nx;
                    f32 ny;
                    f32 nz;

                    nx = wakeI - wakeX;
                    ny = 16.0f;
                    nz = wakeI - wakeZ;
                    len = 1.0f / sqrtf(nx * nx + ny * ny + nz * nz);
                    nx *= len;
                    ny *= len;
                    nz *= len;

                    k = nx * jetSki->leftDir.x + nz * jetSki->leftDir.z;
                    if (k > 0.0f) {
                        k = 0.2f + 2.0f * k;
                    } else {
                        k = 0.2f - 2.0f * k;
                    }
                    if (jetSki->hullSubstepSpeed > fadeEnd) {
                        k = 0.0f;
                    } else if (jetSki->hullSubstepSpeed >= fadeStart) {
                        k = k * (fadeEnd - jetSki->hullSubstepSpeed) / (fadeEnd - fadeStart);
                    }
                    push = k * (wakeI / 8.0f);
                    p->vel.x += push * (nx * hScale / 32.0f);
                    p->vel.y += push * (ny * vScale / 32.0f);
                    p->vel.z += push * (nz * hScale / 32.0f);
                }

                if (base > 0.0f && jetSki->hullSubstepSpeed > effectMin) {
                    s32 baseI = base;
                    f32 nx;
                    f32 ny;
                    f32 nz;

                    nx = baseI - baseX;
                    ny = 16.0f;
                    nz = baseI - baseZ;
                    len = 1.0f / sqrtf(nx * nx + ny * ny + nz * nz);
                    ny *= len;
                    // TODO (0.045f - 0.01f) is a weird expression, but I'm not sure what that is
                    p->vel.y += ny * ((jetSki->hullSubstepSpeed - effectMin) / (effectMax - effectMin)
                                      * (effectScale / 32.0f) * ((jetSki->buoyancyForceScale - 0.01f) / (0.045f - 0.01f)));
                }
            }
        } else {
            x = p->pos.x;
            z = p->pos.z;
            gridX = x & ~0x3F;
            gridZ = z & ~0x3F;
            x = gridX - x;
            z = gridZ - z;
            h00 = GetWaveHeightAt(gridX, gridZ);
            if (z < x) {
                nx = GetWaveHeightAt(gridX, gridZ + 0x40);
                nz = (f32)h00 - nx;
                nx = nx - GetWaveHeightAt(gridX + 0x40, gridZ + 0x40);
            } else {
                nz = GetWaveHeightAt(gridX + 0x40, gridZ);
                nx = (f32)h00 - nz;
                nz = nz - GetWaveHeightAt(gridX + 0x40, gridZ + 0x40);
            }
            len = 1.0f / sqrtf(4096.0f * (4096.0f + nx * nx + nz * nz));
            nx *= len;
            ny = 4096.0f * len;
            nz *= len;
            force = nz * z + (nx * x + ny * (heightOffset + h00 - p->pos.y));
            if (force >= 0.0f) {
                p->flags |= 1;
                force *= jetSki->buoyancyForceScale;
                if (force > forceCap) {
                    force = forceCap;
                }
                if (isCpuControlled == 0) {
                    HullBuoyancyForceTotal[player] += force;
                }
                if (isCpuControlled == 1) {
                    p->vel.x += 4.0f * (force * nx);
                    p->vel.y += 4.0f * (force * ny);
                    p->vel.z += 4.0f * (force * nz);
                } else {
                    p->vel.x += force * nx;
                    p->vel.y += force * ny;
                    p->vel.z += force * nz;
                }
            } else {
                p->flags &= 0xFFFE;
            }
        }
    }

    if (isCpuControlled == 1) {
        for (i = 0; i < 4; i++) {
            ApplySubmergedHullKeelDamping(jetSki);
        }
    } else {
        ApplySubmergedHullKeelDamping(jetSki);
    }
}
