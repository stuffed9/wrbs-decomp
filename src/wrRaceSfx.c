#include <string.h>
#include <math.h>
#include <dolphin.h>
#include <musyx.h>
#include "placeholder.h"
#include <wr/camera.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/racersfxstate.h>
#include <wr/soundstack.h>
#include <wr/wrAmbientSfx.h>
#include <wr/wrMainMenu.h>
#include <wr/wrRaceSfx.h>
#include <wr/wrSndArchive.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>

// The race sound: per-racer engine and impact sfx, the nearest rival, and the layered sfx groups (.dgn data).
// The file name is a guess.

// One group in dgnfiles.obj.
typedef struct DgnFileEntry {
    u32 offset;      // 0x0
    u32 size;        // 0x4
    char name[0x20]; // 0x8
} DgnFileEntry;

typedef struct DgnFile {
    u32 unk0;
    DgnFileEntry entries[1]; // 0x4
} DgnFile;

extern OSHeapHandle SoundHeap;
extern char** SfxGroupNames;
extern u8* SoundDefaultVolumes;
extern s32 SfxNumFx;
extern s32 SfxNumGroupNames;
extern s32 SoundMode;
extern u8 SoundVolumeCurve[];
extern s32 SineTableQ16[];
extern u32* GroupOffsets;

extern JetSki JetSkis[];
extern s32 NextGameState;
extern s16 NumHumanPlayers;
extern s16 GameKind_80690fe6;
extern s16 RaceControlModeMaybe;
extern s16 CourseId;
extern s16 KeepCourseDataLoadedMaybe;
extern u32 DgnFilesAramAddr;
extern u32 DgnFilesSize;
extern u8 SoundTestCheatEnabled;
extern const u8 lbl_8016DBC8[];
extern s32 rand(void);

static s32 lbl_805A2F40[2][15];
static SfxGroup* CourseSfxGroups[2][44];
static s32 lbl_805A3118[8];
RacerSfxState RacerSfxStates[5];

extern s8 lbl_806912A8;
extern u8 lbl_806912A9;
extern s32 lbl_806912AC;
extern f32 lbl_806912CC;
extern f32 NearestRivalSfxPitchFactor;
extern f32 NearestRivalSfxVolumeFactor;
extern f32 NearestRivalSfxPan[2];
extern s32 IsRaceEndLeaderboardCameraActive;
extern u8 lbl_806912B0;
extern u8 lbl_806912B4[8];
extern s32 lbl_806912BC;
extern s8 IntroCameraActive;
extern u8 PitCrewVoiceEnabledMaybe;
extern s16 WeatherOrRaceIndex;
extern s16 CourseDifficulty;
extern s16 lbl_80690AAC;
extern u8 lbl_80690720[8];
extern s32 ChampionshipScore[8];
extern const s16 ChampionshipPointsPerRank[10];
extern const s16 ChampionshipQualifyingPoints[3][8];
extern const CharacterVoices lbl_8016DC28[];
extern s32 NumCharactersInRace;
extern RaceContext RaceContexts[];
extern Camera Cameras[];

void UpdateRacerEngineAndImpactSfx(RacerSfxState* s, JetSki* ski, s32 racer);
void UpdateRacerSfxLayersMaybe_8003c168(RacerSfxState* s, s8 racer);

void InitRaceSoundGroups(void) {
    DgnFile* file;
    DgnFileEntry* entries;
    s32 j;
    s32 i;
    s32 character;

    lbl_806912CC = 0.0f;
    for (i = 0; i < 2; i++) {
        for (j = 0; j < 15; j++) {
            lbl_805A2F40[i][j] = -1;
        }
    }
    if (KeepCourseDataLoadedMaybe == 0) {
        file = ReadFromAram(NULL, DgnFilesAramAddr, DgnFilesSize, 1);
        if (file != NULL) {
            for (i = 0; i < 2; i++) {
                for (j = 0; j < 44; j++) {
                    if (CourseSfxGroups[i][j] == NULL) {
                        if (file->entries[j].size == 0) {
                            CourseSfxGroups[i][j] = NULL;
                        } else {
                            CourseSfxGroups[i][j] =
                                CreateDgnGroup((u8*)file + file->entries[j].offset, file->entries[j].size, file->entries[j].name);
                        }
                    }
                }
            }
            for (i = 0; i < 5; i++) {
                if (i == 4) {
                    entries = &file->entries[100];
                } else {
                    character = JetSkis[i].character;
                    if (character >= 8) {
                        character = 7;
                    }
                    if (character < 0) {
                        character = 0;
                    }
                    if (JetSkis[i].dolphinMode != 0) {
                        character = 9;
                    }
                    entries = &file->entries[character * 7 + 44];
                }
                for (j = 0; j < 7; j++) {
                    if ((&RacerSfxStates[i].engineGroup)[j] == NULL) {
                        (&RacerSfxStates[i].engineGroup)[j] =
                            CreateDgnGroup((u8*)file + entries[j].offset, entries[j].size, entries[j].name);
                        ResumeSfxLoopGroup((&RacerSfxStates[i].engineGroup)[j], 0xFFFFFFFF);
                    }
                }
            }
            OSFreeToHeap(__OSCurrHeap, file);
        } else {
            memset(RacerSfxStates, 0, sizeof(RacerSfxStates));
        }
    }
    for (i = 0; i < 5; i++) {
        memset(&RacerSfxStates[i], 0, 0x88);
        RacerSfxStates[i].champTimer_0x34 = 0x1C2;
        RacerSfxStates[i].rankJingleCooldown = 1;
        RacerSfxStates[i].countdownRevVoice = -1;
    }
    for (i = 0; i < 8; i++) {
        lbl_805A3118[i] = 0;
    }
    LoadCourseSrmData(CourseId);
    SetupPitCrewSoundQueue();
    ResetNearestRivalSfxParams();
    if (KeepCourseDataLoadedMaybe == 0) {
        lbl_806912A8 = 0;
        lbl_806912A9 ^= 1;
    }
    lbl_806912AC = 0;
}

void SetupPitCrewSoundQueue(void) {
    u32 character;

    character = JetSkis[0].character;
    if (JetSkis[0].character >= 8U) {
        character = 7;
    }
    if (GameKind.numPlayers == 1 && NextGameState != 10) {
        if (GameKind.kind != 5) {
            if (SoundTestCheatEnabled == 0) {
                InitSoundQueue(GroupOffsets[lbl_8016DBC8[character] + 2], 0x1D, 0x19, 0);
                return;
            }
            InitSoundQueue(GroupOffsets[10], 0x1D, 0x19, 0);
            return;
        }
        InitSoundQueue(GroupOffsets[13], 0x57, 0x19, 0x10);
        return;
    }
    InitSoundQueue(GroupOffsets[11], 0x2F, -1, 0);
}

void StopRaceSfxLoopGroups(void) {
    s32 i;
    s32 j;

    for (i = 0; i < 5; i++) {
        for (j = 0; j < 7; j++) {
            if ((&RacerSfxStates[i].engineGroup)[j] != NULL) {
                StopSfxLoopGroup((&RacerSfxStates[i].engineGroup)[j]);
            }
        }
    }
    for (j = 0; j < 2; j++) {
        for (i = 0; i < 22; i++) {
            if (CourseSfxGroups[j][i] != NULL) {
                StopSfxLoopGroup(CourseSfxGroups[j][i]);
            }
        }
    }
}

void ResumeRaceSfxLoopGroups(void) {
    s32 i;
    s32 j;

    for (i = 0; i < 5; i++) {
        for (j = 0; j < 7; j++) {
            if ((&RacerSfxStates[i].engineGroup)[j] != NULL) {
                ResumeSfxLoopGroup((&RacerSfxStates[i].engineGroup)[j], 0xFFFFFFFF);
            }
        }
    }
    for (j = 0; j < 2; j++) {
        for (i = 0; i < 22; i++) {
            if (CourseSfxGroups[j][i] != NULL) {
                ResumeSfxLoopGroup(CourseSfxGroups[j][i], 0xFFFFFFFF);
            }
        }
    }
}

void FreeRaceSoundGroups(void) {
    s32 i;
    s32 j;

    for (j = 0; j < 7; j++) {
        for (i = 0; i < 5; i++) {
            if ((&RacerSfxStates[i].engineGroup)[j] != NULL) {
                StopSfxLoopGroup((&RacerSfxStates[i].engineGroup)[j]);
                FreeDgnGroup((&RacerSfxStates[i].engineGroup)[j]);
            }
            (&RacerSfxStates[i].engineGroup)[j] = NULL;
        }
    }
    for (i = 0; i < 44; i++) {
        for (j = 0; j < 2; j++) {
            if (CourseSfxGroups[j][i] != NULL) {
                FreeDgnGroup(CourseSfxGroups[j][i]);
            }
            CourseSfxGroups[j][i] = NULL;
        }
    }
    FreeCourseSrmData();
    ResetSoundQueue();
}

void UpdateRacerSfxParamsMaybe(RacerSfxState* s, JetSki* ski) {
    f32 dx;
    f32 dz;
    f32 horizSpeedSq;
    f32 speed;
    f32 sign;
    f32 lean;
    f32 level;
    f32 climb;

    dx = ski->position.x - ski->prevFramePosition.x;
    dz = ski->position.z - ski->prevFramePosition.z;
    if (ski->isWet == 0) {
        s->prevInput_0x90 = s->input_0x90;
        s->input_0x90 = s->prevInput_0x90 + -s->prevInput_0x90 * (1.0f / 32);
        s->prevInput_0x94 = s->input_0x94;
        s->input_0x94 = s->prevInput_0x94 + (1.0f / 8) * -s->prevInput_0x94;
        s->timer_0x84 = 0;
        s->input_0x90 = s->prevInput_0x90 + (1.0f / 32) * -s->prevInput_0x90;
        s->unk_0x80 += (1.0f / 8) * -s->unk_0x80;
        s->input_0x98 *= 0.875f;
    } else {
        horizSpeedSq = dx * dx + dz * dz;
        lean = ski->forwardDir.z * s->prevVec_0x84[2] + ski->forwardDir.x * s->prevVec_0x84[0] + ski->forwardDir.y * s->prevVec_0x84[1];
        sign = lean < 0.0f ? -1.0f : 1.0f;
        lean = lean >= 0.0f ? lean : -lean;
        climb = lean * 20.0f;
        speed = 0.0f;
        if (horizSpeedSq > 0.0f) {
            speed = sqrtf(horizSpeedSq) / 30.0f;
        }
        if (ski->justEnteredWater != 0 && (ski->velocity.y >= 0.0f ? ski->velocity.y : -ski->velocity.y) > 1.0f) {
            s->timer_0x84 = 15;
            s->rate_0x94 = 0.25f;
            s->target_0x94 = 1.0f;
        } else if (s->prevUnk_0xcf0 < 0.0f && ski->velocity.y > 0.0f) {
            s->timer_0x84 = 0;
            lean = 1.0f;
            s->target_0x94 = 0.0f;
            s->rate_0x94 = 0.25f;
        } else if (s->prevUnk_0xcf0 > 0.0f && ski->velocity.y < 0.0f) {
            s->target_0x94 = s->prevUnk_0xcf0 - ski->velocity.y;
            s->target_0x94 /= 0.2f;
            if (s->target_0x94 > 0.75f) {
                s->target_0x94 = 0.75f;
            }
            s->timer_0x84 = 10;
            s->rate_0x94 = 0.25f;
        }
        s->prevUnk_0xcf0 = ski->velocity.y;
        if (s->timer_0x84 > 0) {
            s->timer_0x84--;
            s->prevInput_0x94 = s->input_0x94;
            level = 0.75f * speed > 1.0f ? 1.0f : 0.75f * speed;
            s->input_0x94 = s->prevInput_0x94 + s->rate_0x94 * ((lean <= 0.1f ? 1.0f - 10.0f * lean : 0.0f) * level * s->target_0x94 - s->prevInput_0x94);
        } else {
            s->prevInput_0x94 = s->input_0x94;
            s->input_0x94 = s->prevInput_0x94 + 0.25f * -s->prevInput_0x94;
            s->unk_0x80 += 0.25f * -s->unk_0x80;
        }
        if ((*(u32*)&ski->input & 0x100) && speed < 1.0f) {
            speed = 1.0f;
        }
        level = climb * speed;
        if (level > 1.0f) {
            level = 1.0f;
        }
        s->prevInput_0x90 = s->input_0x90;
        s->input_0x90 = s->prevInput_0x90 + (1.0f / 8) * (level - s->prevInput_0x90);
        s->unk_0x80 += 0.25f * (0.75f * (level * sign) - s->unk_0x80);
        s->input_0x98 += 0.25f * (s->target_0x98 - s->input_0x98);
    }
    s->prevVec_0x84[0] = ski->leftDir.x;
    s->prevVec_0x84[1] = ski->leftDir.y;
    s->prevVec_0x84[2] = ski->leftDir.z;
}

// TODO: UpdateRacerEngineAndImpactSfx (0x80039F38) is not decompiled yet.

void ResetNearestRivalSfxParams(void) {
    NearestRivalSfxPitchFactor = 1.0f;
    NearestRivalSfxVolumeFactor = 0.0f;
    NearestRivalSfxPan[0] = 64.0f;
    NearestRivalSfxPan[1] = 0.0f;
}

void CalcPositionalSfxParamsMaybe_8003b16c(f32* listenerPos, f32* sourcePos, f32* listenerVel, f32* sourceVel, s32* pan) {
    f32 dist;
    f32 dx;
    f32 dz;
    f32 nextDist;
    f32 closing;
    f32 pitch;
    f32 volume;

    dx = sourcePos[0] - listenerPos[0];
    dz = sourcePos[2] - listenerPos[2];
    dist = 0.0f;
    if (dx * dx + dz * dz > 0.0f) {
        dist = sqrtf(dx * dx + dz * dz);
    }
    dx += sourceVel[0] - listenerVel[0];
    dz += sourceVel[2] - listenerVel[2];
    nextDist = 0.0f;
    if (dx * dx + dz * dz > 0.0f) {
        nextDist = sqrtf(dx * dx + dz * dz);
    }
    closing = dist - nextDist;
    if (closing > 300.0f) {
        closing = 300.0f;
    }
    pitch = 1.0f / (1.0f - closing / 400.0f);
    if (dist < 360.0f) {
        volume = 127.0f;
    } else if (closing > 0.0f) {
        volume = 127.0f - (dist - 360.0f) / 18.0f;
    } else {
        volume = 127.0f - (dist - 360.0f) * (1.0f / 16);
    }
    volume /= 127.0f;
    if (volume < 0.0f) {
        volume = 0.0f;
    }
    if (IsRaceEndLeaderboardCameraActive != 0) {
        volume *= 2.0f;
    }
    if (IsRaceEndLeaderboardCameraActive != 0) {
        NearestRivalSfxVolumeFactor += (1.0f / 16) * (volume - NearestRivalSfxVolumeFactor);
        NearestRivalSfxPitchFactor += (1.0f / 16) * ((0.1f + pitch) - NearestRivalSfxPitchFactor);
        NearestRivalSfxPan[0] += (1.0f / 16) * (pan[0] - NearestRivalSfxPan[0]);
        NearestRivalSfxPan[1] += (1.0f / 16) * (pan[1] - NearestRivalSfxPan[1]);
        return;
    }
    NearestRivalSfxVolumeFactor += 0.25f * (volume - NearestRivalSfxVolumeFactor);
    NearestRivalSfxPitchFactor += 0.25f * ((0.1f + pitch) - NearestRivalSfxPitchFactor);
    NearestRivalSfxPan[0] += 0.25f * (pan[0] - NearestRivalSfxPan[0]);
    NearestRivalSfxPan[1] += 0.25f * (pan[1] - NearestRivalSfxPan[1]);
}

// Once per frame in a race: the pit crew's start voice, the course sfx fade-out, each human racer's sfx and reverb,
// the nearest CPU racer's positional sfx, and a random rival voice.
// TODO: frame 0x1B0, original 0x1B8 (locals 0x10 lower, waves/weather 6 lower); the first rank load is an lhau where
// the original has lha + addi; the pan math lacks the original's `fmr` copy of invDist.
void UpdateRaceSfx(void) {
    Camera* camera;
    JetSki* player;
    s32 i;
    s32 j;
    s32 nearest;
    s32 voice;
    s32 rank;
    s32 announceConditions;
    s32 zone;
    f32 reverb;
    f32 minDistSq;
    f32 listenerX;
    f32 listenerZ;
    f32 dx;
    f32 dz;
    f32 distSq;
    f32 dist;
    f32 invDist;
    f32 front;
    f32 side;
    s32 pan[2];
    f32 listenerPos[3];
    f32 listenerVel[3];
    f32 sourcePos[3];
    f32 sourceVel[3];
    s16 waves;
    s16 weather;

    camera = &Cameras[0];
    if (NextGameState == 9) {
        return;
    }
    lbl_806912B0 = 0;
    if (lbl_806912A8 == 0 && IntroCameraActive != 0 && PitCrewVoiceEnabledMaybe != 0 && GameKind.kind == 0) {
        announceConditions = 0;
        voice = 0;
        if (WeatherOrRaceIndex < lbl_80690AAC - 1) {
            // The worst place that still qualifies for the next race.
            for (rank = 7; rank > 0; rank--) {
                if (ChampionshipScore[0] + ChampionshipPointsPerRank[rank] >= ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex]) {
                    break;
                }
            }
            if (rank == 7) {
                announceConditions = -1;
            } else {
                voice = 11 - rank;
            }
            if (WeatherOrRaceIndex != lbl_80690AAC - 2 && announceConditions == 0) {
                announceConditions = (rand() & 3) == 0;
            }
        } else {
            voice = (rand() & 1) + 12;
        }
        if (CourseId == 0 || (WeatherOrRaceIndex == 0 && GameKind.difficulty == 0)) {
            announceConditions = 0;
            voice = 0;
        }
        if (announceConditions != 0) {
            GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
            if (waves < 0 || waves >= 6) {
                waves = 0;
            }
            voice = lbl_80690720[waves];
            if (voice == 1 && (CourseId == 2 || CourseId == 8 || weather > 0)) {
                voice = 2;
            }
            if (announceConditions > 0 && GameKind.difficulty == 0 && (lbl_806912A9 & 1)) {
                voice = 0;
            }
        }
        QueueVoiceSfx(0, voice, 1, 0, 0, 0);
    }
    if (NextGameState != 9 && GameKind.kind != 7) {
        lbl_806912A8 = 1;
    }

    for (i = 0; i < 2; i++) {
        for (j = 0; j < 22; j++) {
            if (CourseSfxGroups[i][j] != NULL) {
                CourseSfxGroups[i][j]->volume *= 0.25;
                if (CourseSfxGroups[i][j]->volume < 1) {
                    StopSfxLoopGroup(CourseSfxGroups[i][j]);
                }
            }
        }
    }

    for (i = 0; i < NumHumanPlayers; i++) {
        UpdateRacerEngineAndImpactSfx(&RacerSfxStates[i], &JetSkis[i], i);
        UpdateRacerSfxLayersMaybe_8003c168(&RacerSfxStates[i], i);
        RacerSfxStates[i].ambientZoneLevel =
            GetAmbientZoneReverb(GetAmbientZoneAtPos(JetSkis[i].position.x, JetSkis[i].position.y, JetSkis[i].position.z), 1);
    }

    if (NumHumanPlayers == 1) {
        if (IsRaceEndLeaderboardCameraActive == 0) {
            zone = GetAmbientZoneAtPos(JetSkis[0].position.x, JetSkis[0].position.y, JetSkis[0].position.z);
            UpdateAmbientZoneCrossfadeMaybe_8003d584(zone);
            reverb = GetAmbientZoneReverb(zone, 0);
        } else {
            reverb = 0.0f;
        }
        lbl_806912CC += 0.5f * (reverb - lbl_806912CC);
        for (j = 0; j < 7; j++) {
            (&RacerSfxStates[0].engineGroup)[j]->reverb = lbl_806912CC;
        }
    }

    // The nearest CPU racer plays through RacerSfxStates[4].
    if (NumHumanPlayers < 2 && NumCharactersInRace > 1) {
        player = &JetSkis[0];
        minDistSq = 4000.0f * 4000.0f;
        listenerX = player->position.x;
        listenerZ = player->position.z;
        nearest = -1;
        RacerSfxStates[0].unk_0x10 = 0;
        if (IsRaceEndLeaderboardCameraActive != 0 && lbl_806912BC == 0) {
            RestartSfxLoopGroup(RacerSfxStates[4].engineGroup);
            RestartSfxLoopGroup(RacerSfxStates[4].engineGroupAlt);
            RestartSfxLoopGroup(RacerSfxStates[4].loopGroup_0x90);
            RestartSfxLoopGroup(RacerSfxStates[4].loopGroup_0x98);
        }
        if (IsRaceEndLeaderboardCameraActive != 0) {
            listenerX = camera->camPos.x;
            listenerZ = camera->camPos.z;
        }
        for (i = NumCharactersInRace - 1; i > 0; i--) {
            dx = listenerX - JetSkis[i].position.x;
            dz = listenerZ - JetSkis[i].position.z;
            if (IsRaceEndLeaderboardCameraActive != 0) {
                if (lbl_805A3118[i] >= 30) {
                    continue;
                }
                if (RaceContexts[i].raceFinished != 0) {
                    lbl_805A3118[i]++;
                }
            }
            distSq = dx * dx + dz * dz;
            if (distSq < minDistSq) {
                minDistSq = distSq;
                nearest = i;
            }
        }
        if (IsRaceEndLeaderboardCameraActive != 0) {
            listenerPos[0] = camera->camPos.x;
            listenerPos[1] = camera->camPos.y;
            listenerPos[2] = camera->camPos.z;
            listenerVel[0] = 0.0f;
            listenerVel[1] = 0.0f;
            listenerVel[2] = 0.0f;
        } else {
            listenerPos[0] = player->position.x;
            listenerPos[1] = player->position.y;
            listenerPos[2] = player->position.z;
            listenerVel[0] = player->velocity.x;
            listenerVel[1] = player->velocity.y;
            listenerVel[2] = player->velocity.z;
        }
        if (nearest >= 0) {
            sourcePos[0] = JetSkis[nearest].position.x;
            sourcePos[1] = JetSkis[nearest].position.y;
            sourcePos[2] = JetSkis[nearest].position.z;
            sourceVel[0] = JetSkis[nearest].velocity.x;
            sourceVel[1] = JetSkis[nearest].velocity.y;
            sourceVel[2] = JetSkis[nearest].velocity.z;
        } else {
            nearest = 1;
            sourcePos[0] = 3000.0f + listenerPos[0];
            sourcePos[1] = 3000.0f + listenerPos[1];
            sourcePos[2] = 3000.0f + listenerPos[2];
            sourceVel[0] = 0.0f;
            sourceVel[1] = 0.0f;
            sourceVel[2] = 0.0f;
        }
        dx = sourcePos[0] - listenerPos[0];
        dz = sourcePos[2] - listenerPos[2];
        distSq = dx * dx + dz * dz;
        if (distSq <= 0.0f) {
            pan[0] = 64;
            pan[1] = 0;
        } else {
            dist = sqrtf(distSq);
            invDist = 1.0f / dist;
            front = invDist * (camera->field14_0x74 * dz + camera->field13_0x70 * dx);
            side = invDist * (camera->field14_0x74 * dx - camera->field13_0x70 * dz);
            if (front < 0.0f) {
                pan[1] = (u8)(0.5f + 127.0f * -front);
            } else {
                pan[1] = 0;
            }
            pan[0] = (u8)(127 - (s32)(0.5f + 63.5f * (1.0f + side)));
        }
        CalcPositionalSfxParamsMaybe_8003b16c(listenerPos, sourcePos, listenerVel, sourceVel, pan);
        if (RaceContexts[nearest].raceFinished == 0) {
            UpdateRacerEngineAndImpactSfx(&RacerSfxStates[4], &JetSkis[nearest], nearest);
        }
        for (j = 0; j < 7; j++) {
            (&RacerSfxStates[4].engineGroup)[j]->pitchScale = 8192.0f * NearestRivalSfxPitchFactor;
            (&RacerSfxStates[4].engineGroup)[j]->volume = 127.0f * NearestRivalSfxVolumeFactor;
            (&RacerSfxStates[4].engineGroup)[j]->pan = NearestRivalSfxPan[0];
            (&RacerSfxStates[4].engineGroup)[j]->surroundPan = NearestRivalSfxPan[1];
            (&RacerSfxStates[4].engineGroup)[j]->reverb = lbl_806912CC;
        }
        UpdateRacerSfxLayersMaybe_8003c168(&RacerSfxStates[4], nearest);
    }

    if (lbl_806912B0 != 0 && (NumHumanPlayers > 1 || (lbl_806912B4[0] == 0 && lbl_806912B0 > 1))) {
        if (NumHumanPlayers > 1) {
            i = rand() % lbl_806912B0;
        } else {
            i = rand() % (lbl_806912B0 - 1) + 1;
        }
        QueueVoiceSfx(lbl_8016DC28[JetSkis[lbl_806912B4[i]].character].unk0[0], 0, 8, 0, 1, 4);
    }
    lbl_806912BC = IsRaceEndLeaderboardCameraActive;
}

void UpdateRacerSfxLayersMaybe_8003c168(RacerSfxState* s, s8 racer) {
    rand();
    if (GameKind_80690fe6 == 0 && racer < NumHumanPlayers && s->rankJingleCooldown == 0) {
        if (s->prevRank > s->rank) {
            s->rankJingleCooldown = 1;
            if (s->rank != 0) {
                PlaySfx(0xC4, 0x7F, 0x40);
            } else {
                PlaySfx(0xC2, 0x7F, 0x40);
            }
        } else if (s->prevRank < s->rank) {
            s->rankJingleCooldown = 1;
            PlaySfx(0xC3, 0x7F, 0x40);
        }
    }
    s->prevRank = s->rank;
    if (s->rankJingleCooldown != 0) {
        s->rankJingleCooldown--;
    }
    if (s->landingCooldown > 0) {
        s->landingCooldown--;
    }
    if (s->landingLevel != s->prevLandingLevel) {
        if (s->landingLevel != 0) {
            if (s->landingCooldown == 0 && s->landingLevel > 10 && RaceControlModeMaybe >= 3) {
                if (s->unk_0x30 != 3) {
                    PlaySfxGroupOneShot(s->landingGroup, (s->landingLevel * 0xFFFF) / 127);
                } else {
                    PlaySfxGroupOneShot(s->landingGroupAlt, (s->landingLevel * 0xFFFF) / 127);
                }
                s->landingCooldown = 10;
            }
            s->landingLevel = 1;
        }
        s->prevLandingLevel = s->landingLevel;
    }
    UpdateSfxLoopGroup(s->engineGroup, 65535.0f * s->engineInput);
    UpdateSfxLoopGroup(s->loopGroup_0x98, 65535.0f * s->input_0x98);
    if (racer < NumHumanPlayers) {
        UpdateSfxLoopGroup(s->engineGroupAlt, 65535.0f * s->engineInput);
    }
    UpdateSfxLoopGroup(s->loopGroup_0x90, 65535.0f * s->input_0x90);
    UpdateSfxLoopGroup(s->loopGroup_0x94, 65535.0f * s->input_0x94);
    if (s->crashSfxState == 0x21 && racer < NumHumanPlayers) {
        if (*(s32*)((u8*)&JetSkis[racer] + 0xDCC) != 10) {
            PlaySfx(0x12, 0x7F, 0x40);
        }
        s->crashSfxTimer = 0x78;
        s->crashSfxState = 0x22;
    }
    if (s->crashSfxTimer != 0) {
        s->crashSfxTimer--;
    }
    if (GameKind_80690fe6 == 0 && racer == 0) {
        if (s->champTimer_0x34 != 0) {
            s->champTimer_0x34--;
        } else if (s->unk_0x10 == 1 && s->prevUnk_0x10 == 0 && s->champTimer_0x38 <= 0) {
            s->champTimer_0x34 = 0x1C2;
        }
        if (s->unk_0x10 == 0) {
            if (s->champTimer_0x38 != 0) {
                s->champTimer_0x38--;
            }
        } else {
            s->champTimer_0x38 = 10;
        }
        s->prevUnk_0x10 = s->unk_0x10;
    }
}

SfxGroup* CreateDgnGroup(void* data, u32 size, char* name) {
    SfxGroup* group;
    void* base;
    u32 i;
    s32 j;
    PAD_STACK(8);

    group = OSAllocFromHeap(SoundHeap, size + 0x14);
    memcpy(&group->data, data, size);
    group->state = 0;
    base = &group->data.numLayers;
    for (i = 0; i < group->data.numLayers; i++) {
        group->data.layers[i].voice = -1;
        group->data.layers[i].volumeCurve.points = (SfxCurvePoint*)((u32)base + (u32)group->data.layers[i].volumeCurve.points);
        group->data.layers[i].pitchCurve.points = (SfxCurvePoint*)((u32)base + (u32)group->data.layers[i].pitchCurve.points);
    }
    group->volume = 0x7F;
    group->pitchScale = 0x2000;
    group->pan = 0x40;
    group->surroundPan = 0;
    group->reverb = 0;
    group->masterVolume = 0x7F;
    if (name != NULL) {
        for (j = SfxNumFx; j < SfxNumGroupNames; j++) {
            if (strcmp(SfxGroupNames[j], name) == 0) {
                group->masterVolume = SoundDefaultVolumes[j * 2];
                break;
            }
        }
    }
    return group;
}

SfxGroup* LoadDgnGroup(DgnGroupDesc* desc) {
    u32 size;
    void* data;
    SfxGroup* group;

    data = LoadSndFile(desc->name, &size, 1);
    if (data == NULL) {
        return NULL;
    }
    group = CreateDgnGroup(data, size, desc->name);
    OSFreeToHeap(__OSCurrHeap, data);
    return group;
}

void ResumeSfxLoopGroup(SfxGroup* group, u32 input) {
    group->state = 0;
    if (input != 0xFFFFFFFF) {
        UpdateSfxLoopGroup(group, input);
    }
}

u32 EvalSfxCurve(SfxCurve* curve, s32 x) {
    u32 n = curve->numPoints;
    u32 i;
    SfxCurvePoint* points = curve->points;
    s32 x0;
    s32 x1;
    s32 y0;
    s32 y1;

    if (x <= points[0].x) {
        return points[0].yAndMode & 0x0FFFFFFF;
    }
    if (x >= points[n - 1].x) {
        return points[n - 1].yAndMode & 0x0FFFFFFF;
    }
    for (i = 0; i < n - 1; i++) {
        if (x < points[i + 1].x) {
            x0 = points[i].x;
            x1 = points[i + 1].x;
            y0 = points[i].yAndMode & 0x0FFFFFFF;
            y1 = points[i + 1].yAndMode & 0x0FFFFFFF;
            x -= x0;
            switch (points[i + 1].yAndMode & 0xF0000000) {
            case 0x10000000:
                return y0 + (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) >> 16);
            case 0x20000000:
                return y1 - (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0) + 1024]) >> 16);
            default:
            case 0:
                return y0 + (x * (y1 - y0)) / (x1 - x0);
            }
        }
    }
    return 0;
}

void UpdateSfxLoopGroup(SfxGroup* group, u32 input) {
    u32 i;
    SfxGroupData* data;
    u8 volume;
    u32 pitch;
    u8 scaled;
    u32 bend;

    if (group->state == 1) {
        return;
    }
    if (group->volume == 0 && group->state != 2) {
        StopSfxLoopGroup(group);
        group->state = 0;
        return;
    }
    if (group->volume > 0x7F) {
        group->volume = 0x7F;
    }
    data = &group->data;
    for (i = 0; i < data->numLayers; i++) {
        volume = EvalSfxCurve(&data->layers[i].volumeCurve, input);
        pitch = EvalSfxCurve(&data->layers[i].pitchCurve, input);
        data->layers[i].voice = SndFXCheck(data->layers[i].voice);
        if (data->layers[i].voice == -1) {
            data->layers[i].curVolume = 0;
            data->layers[i].voice = StartSfxWithVolume(group->data.layers[i].sfxId, 0x7F, 0, 0x40);
        }
        scaled = (group->masterVolume * (u8)((volume * SoundVolumeCurve[group->volume]) >> 7)) >> 7;
        if (scaled != data->layers[i].curVolume) {
            data->layers[i].curVolume = scaled;
            SndFXCtrl(data->layers[i].voice, 7, scaled);
        }
        if (scaled != 0) {
            bend = (pitch * group->pitchScale) >> 13;
            if (bend >= 0x4000) {
                bend = 0x3FFF;
            }
            SndFXCtrl14(data->layers[i].voice, 0x84, bend);
            SndFXCtrl(data->layers[i].voice, 0xA, group->pan);
            if (SoundMode >= 2) {
                SndFXCtrl(data->layers[i].voice, 0x83, group->surroundPan);
            }
            SndFXCtrl(data->layers[i].voice, 0x5B, group->reverb);
        }
    }
}

void PlaySfxGroupOneShot(SfxGroup* group, u32 input) {
    u32 i;
    SfxGroupData* data;
    u32 bend;
    u8 scaled;
    u32 pitch;
    u8 volume;

    if (group->volume > 0x7F) {
        group->volume = 0x7F;
    }
    data = &group->data;
    for (i = 0; i < data->numLayers; i++) {
        volume = EvalSfxCurve(&data->layers[i].volumeCurve, input);
        pitch = EvalSfxCurve(&data->layers[i].pitchCurve, input);
        if (volume != 0) {
            data->layers[i].curVolume = 0;
            data->layers[i].voice = StartSfxWithVolume(group->data.layers[i].sfxId, 0x7F, 0, 0x40);
            scaled = (group->masterVolume * (u8)((volume * SoundVolumeCurve[group->volume]) >> 7)) >> 7;
            data->layers[i].curVolume = scaled;
            SndFXCtrl(data->layers[i].voice, 7, scaled);
            if (scaled != 0) {
                bend = (pitch * group->pitchScale) >> 13;
                if (bend >= 0x4000) {
                    bend = 0x3FFF;
                }
                SndFXCtrl14(data->layers[i].voice, 0x84, bend);
                SndFXCtrl(data->layers[i].voice, 0xA, group->pan);
                if (SoundMode >= 2) {
                    SndFXCtrl(data->layers[i].voice, 0x83, group->surroundPan);
                }
                SndFXCtrl(data->layers[i].voice, 0x5B, group->reverb);
            }
        }
    }
}

void StopSfxLoopGroup(SfxGroup* group) {
    u32 i;

    group->state = 1;
    for (i = 0; i < group->data.numLayers; i++) {
        if (group->data.layers[i].voice != -1) {
            SndFXKeyOff(group->data.layers[i].voice);
            group->data.layers[i].voice = -1;
        }
    }
}

void RestartSfxLoopGroup(SfxGroup* group) {
    u32 i;

    StopSfxLoopGroup(group);
    group->state = 0;
    group->state = 2;
    for (i = 0; i < group->data.numLayers; i++) {
        SndFXAssignVolGroup2FXId(group->data.layers[i].sfxId, 0xFE);
        group->data.layers[i].voice = StartSfxWithVolume(group->data.layers[i].sfxId, 0x7F, 0, 0x40);
        SndFXAssignVolGroup2FXId(group->data.layers[i].sfxId, 4);
    }
}

void FreeDgnGroup(SfxGroup* group) {
    StopSfxLoopGroup(group);
    OSFreeToHeap(SoundHeap, group);
}

