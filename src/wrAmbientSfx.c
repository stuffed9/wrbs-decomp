#include <string.h>
#include <dolphin.h>
#include "placeholder.h"
#include <musyx.h>
#include <wr/gamekind.h>
#include <wr/racersfxstate.h>
#include <wr/wrRaceSfx.h>
#include <wr/wrAmbientSfx.h>
#include <wr/wrSndArchive.h>
#include <wr/wrSound.h>

// The rain loop and the course ambient zones (.srm files).
// The file name is a guess.

// One ambient zone of a .srm file.
typedef struct SrmZone {
    f32 reverb;       // 0x0: an integer in the file
    f32 level;        // 0x4
    union {
        u32 offset;
        SfxGroup* group;
    } sfx;            // 0x8: an offset in the file, a pointer once loaded
    char name[0x20];  // 0xC
} SrmZone;

typedef struct SrmFile {
    f32 reverb[5];   // 0x0: integers in the file; coloration, mix, time, damping, preDelay
    SrmZone zones[4]; // 0x14
    u16 mapWidth;    // 0xC4
    u16 mapHeight;   // 0xC6
    u8 map[1];       // 0xC8: two zones per byte
} SrmFile;

typedef struct AramSndFile {
    char* name;
    u32 aramAddr;
    u32 size;
} AramSndFile;

extern OSHeapHandle SoundHeap;
extern SND_AUX_REVERBSTD AuxReverbStd;
extern SfxGroup* RainSfxLoopGroupData;
extern s32 NextGameState;
extern s16 NumHumanPlayers;
extern Mtx WorldToCourseMapTexMtx;

static AramSndFile CourseSrmFileTable[11] = {
    { "big_city_bay2.srm", 0, 0 },
    { NULL, 0, 0 },
    { NULL, 0, 0 },
    { "big_city_bay.srm", 0, 0 },
    { "marine_fortress.srm", 0, 0 },
    { NULL, 0, 0 },
    { NULL, 0, 0 },
    { NULL, 0, 0 },
    { "south_island.srm", 0, 0 },
    { "glacier_coast.srm", 0, 0 },
    { NULL, 0, 0 },
};

extern f32 lbl_806912DC;
extern f32 lbl_806912E0;
extern f32 lbl_806912E4;
extern f32 lbl_806912E8;
extern u8 RainSfxKeepPlayingMaybe;

extern SrmFile* CourseSrmData;
extern SfxGroup* ActiveRainSfxLoopGroup;

void StartRainSfxLoop(void) {
    if (ActiveRainSfxLoopGroup == NULL) {
        ActiveRainSfxLoopGroup = RainSfxLoopGroupData;
        ResumeSfxLoopGroup(ActiveRainSfxLoopGroup, 0xFFFFFFFF);
        lbl_806912DC = 0.0f;
        lbl_806912E0 = 127.0f;
    }
    RainSfxKeepPlayingMaybe = NextGameState != 9;
}

void UpdateBackgroundLoopSfxMaybe_8003cd84(f32 input) {
    f32 maxLevel;
    f32 vol;
    f32 pan;
    f32 level;
    s32 i;

    lbl_806912E4 = input;
    if (ActiveRainSfxLoopGroup != NULL) {
        UpdateSfxLoopGroup(ActiveRainSfxLoopGroup, 65535.0f * input);
        maxLevel = 0.0f;
        for (i = 0; i < NumHumanPlayers; i++) {
            level = 1.0f - RacerSfxStates[i].ambientZoneLevel;
            if (level > maxLevel) {
                maxLevel = level;
            }
        }
        vol = 63.0f + 63.0f * maxLevel;
        pan = 127.0f - 127.0f * maxLevel;
        lbl_806912DC += 0.25f * (pan - lbl_806912DC);
        lbl_806912E0 += 0.25f * (vol - lbl_806912E0);
        ActiveRainSfxLoopGroup->volume = lbl_806912E0;
        ActiveRainSfxLoopGroup->surroundPan = lbl_806912DC;
    }
}

void StopRainSfxLoop(void) {
    if (ActiveRainSfxLoopGroup != NULL) {
        StopSfxLoopGroup(ActiveRainSfxLoopGroup);
    }
}

void ResumeRainSfxLoop(void) {
    if (ActiveRainSfxLoopGroup != NULL) {
        ResumeSfxLoopGroup(ActiveRainSfxLoopGroup, 0xFFFFFFFF);
    }
}

void EndRainSfxLoop(void) {
    if (RainSfxKeepPlayingMaybe == FALSE) {
        if (ActiveRainSfxLoopGroup != NULL) {
            StopSfxLoopGroup(ActiveRainSfxLoopGroup);
        }
        ActiveRainSfxLoopGroup = NULL;
    }
}

void LoadCourseSrmFilesToAram(void) {
    void* fileBufs[4];
    u32 srmSize;
    u32 sizes[4];
    u32 offsets[4];
    s32 i;
    SrmFile* srm;
    u32 total;
    s32 j;
    u8* merged;

    for (i = 0; i < 11; i++) {
        if (CourseSrmFileTable[i].name != NULL) {
            srm = LoadSndFile(CourseSrmFileTable[i].name, &srmSize, 1);
            total = srmSize;
            for (j = 0; j < 4; j++) {
                sizes[j] = 0;
                fileBufs[j] = NULL;
                offsets[j] = total;
                fileBufs[j] = LoadSndFile(srm->zones[j].name, &sizes[j], 1);
                total += sizes[j];
            }
            merged = OSAllocFromHeap(__OSCurrHeap, total);
            for (j = 0; j < 4; j++) {
                if (fileBufs[j] == NULL) {
                    srm->zones[j].sfx.offset = 0;
                } else {
                    srm->zones[j].sfx.offset = offsets[j];
                    memcpy(merged + offsets[j], fileBufs[j], sizes[j]);
                    OSFreeToHeap(__OSCurrHeap, fileBufs[j]);
                }
            }
            memcpy(merged, srm, srmSize);
            OSFreeToHeap(__OSCurrHeap, srm);
            CourseSrmFileTable[i].aramAddr = UploadToAram(merged, total);
            CourseSrmFileTable[i].size = total;
            OSFreeToHeap(__OSCurrHeap, merged);
        }
    }
    while (ARGetDMAStatus() != 0) {
    }
}

// TODO: 13 wrong lines: r4/r5 swapped between `base` and the CourseSrmData load of the offset test, and
// `i = 0` scheduled before the `addi` of the table entry. mwcc_whatif.py: the original loads CourseSrmData again
// for ReadFromAram's argument instead of reusing the load of the NULL test, which fixes the schedule (7 lines
// left, registers only); the creation order search wants the offset test's load created later.
// Tried: rewrite_search, `u32 base`, declaration orders, s32 offset/end, no `base` local, `base` after the reverb
// line, in the `if` or before the call, `offset` assigned before its test (16), casts on ReadFromAram's argument or result, a
// union for the file's integers, a fixed-to-float inline. The reverb loop's unroller slots fill 8 bytes of frame.
// Also tried: the alloc assigned in its `if`, `if (CourseSrmData)`, `CourseSrmData->reverb` as the argument, a
// `SrmFile* srm` copy for the reverb line and the base, `base`/`offset`/`end` declared in their blocks, `end` as a
// ternary or with `j < 4` first (all no change or worse). mwcc_whatif.py --greedy: also computing CourseSrmData again
// for `end = CourseSrmData->zones[j]...` leaves 1 line (that reload), so the original reuses the offset test's load
// there too, but numbered as if created before the `base` load (every `base` spelling tried became the same IR temp).
// The IR CSE of the NULL test's load is only stopped by a call, a store or an assignment in between: none is in the asm.
// A cast can't separate the two loads either: the CSE compares the types of the trees, but any two pointer types
// compare equal (IRO_TypesEqual in IroUtil.c). `if (CourseSrmData)` and `if ((u32)CourseSrmData != 0)` still share it:
// unlike the integer index of RaceResultsScreenInit, the shared node is the load itself, under any cast.
// The swapped r4/r5 are the CSE temps of the `base` load and of the offset test's load: the original numbers the
// test's temp as if created before base's (temps are made at their first reuse, base's in the reverb line). Without
// `base`, `(u8*)CourseSrmData` at the call is its own load (21). The permuter's `(scale = 127.0f) * (...)` with an
// `f32 scale` fixes the schedule (7 lines, registers only) but is a fakematch; a plain `scale` local (before or in
// the loop), a float local for the quotient, `127 *`, `* 127.0f` after, the reverb loop counted with `j` or a new
// `k`, an `AramSndFile*` for `end` and `end` assigned before its `if` don't help (ledger has them).
void LoadCourseSrmData(s32 course) {
    s32 idx;
    s32 i;
    s32 j;
    u32 offset;
    u32 end;
    u8* base;
    PAD_STACK(0x8);

    lbl_806912E4 = 0.0f;
    lbl_806912E8 = 0.0f;
    if (CourseSrmData == NULL) {
        if (course == 2 && GameKind.difficulty == 1) {
            idx = 0;
        } else {
            idx = course + 1;
        }
        if (CourseSrmFileTable[idx].aramAddr != 0) {
            CourseSrmData = OSAllocFromHeap(__OSCurrHeap, CourseSrmFileTable[idx].size);
            if (CourseSrmData != NULL) {
                CourseSrmData = ReadFromAram(CourseSrmData, CourseSrmFileTable[idx].aramAddr, CourseSrmFileTable[idx].size, 1);
                for (i = 0; i < 5; i++) {
                    CourseSrmData->reverb[i] = *(s32*)&CourseSrmData->reverb[i] / 16777216.0f;
                }
                for (i = 0; i < 4; i++) {
                    base = (u8*)CourseSrmData;
                    CourseSrmData->zones[i].reverb = 127.0f * (*(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f);
                    if (CourseSrmData->zones[i].sfx.offset != 0) {
                        for (j = i + 1; j < 4; j++) {
                            if (CourseSrmData->zones[j].sfx.offset != 0) {
                                break;
                            }
                        }
                        if (j >= 4) {
                            end = CourseSrmFileTable[idx].size;
                        } else {
                            end = CourseSrmData->zones[j].sfx.offset;
                        }
                        offset = CourseSrmData->zones[i].sfx.offset;
                        CourseSrmData->zones[i].sfx.group =
                            CreateDgnGroup(base + offset, end - offset, CourseSrmData->zones[i].name);
                    }
                    CourseSrmData->zones[i].level = 0.0f;
                }
                AuxReverbStd.coloration = CourseSrmData->reverb[0];
                AuxReverbStd.mix = CourseSrmData->reverb[1];
                AuxReverbStd.time = CourseSrmData->reverb[2];
                AuxReverbStd.damping = CourseSrmData->reverb[3];
                AuxReverbStd.preDelay = CourseSrmData->reverb[4];
                SndAuxCallbackUpdateSettingsReverbSTD(&AuxReverbStd);
            }
        } else {
            CourseSrmData = NULL;
        }
    }
}

u32 GetAmbientZoneAtPos(f32 x, f32 y, f32 z) {
    Vec pos;
    s32 ix;
    u8* cell;
    PAD_STACK(4);

    if (CourseSrmData == NULL) {
        return 0;
    }
    pos.x = x;
    pos.y = y;
    pos.z = z;
    PSMTXMultVec(WorldToCourseMapTexMtx, &pos, &pos);
    pos.x = pos.x < 0.0f ? 0.0f : (pos.x > 1.0f ? 1.0f : pos.x);
    pos.y = pos.y < 0.0f ? 0.0f : (pos.y > 1.0f ? 1.0f : pos.y);
    pos.x *= CourseSrmData->mapWidth;
    pos.y *= CourseSrmData->mapHeight;
    ix = pos.x;
    cell = &CourseSrmData->map[(ix + (s32)pos.y * CourseSrmData->mapWidth) >> 1];
    if (ix & 1) {
        return (*cell >> 4) & 0xF;
    }
    return *cell & 0xF;
}

f32 GetAmbientZoneReverb(s32 zone, u8 unscaled) {
    f32 reverb;
    s32 level;
    u8 zoneIdx;

    if (CourseSrmData == NULL) {
        return 0.0f;
    }
    zoneIdx = zone & 0xC;
    zoneIdx >>= 2;
    reverb = CourseSrmData->zones[zoneIdx].reverb;
    level = zone & 3;
    if (reverb < 0.0f) {
        if (unscaled) {
            return 0.0f;
        }
        level = -level;
    }
    if (!unscaled) {
        return (1.0f / 3) * (reverb * level);
    }
    return (1.0f / 3) * level;
}

void UpdateAmbientZoneCrossfadeMaybe_8003d584(s32 zone) {
    f32 target;
    s32 i;
    u8 zoneIdx;

    if (CourseSrmData == NULL) {
        return;
    }
    zoneIdx = zone & 0xC;
    zoneIdx >>= 2;
    target = (127.0f / 3) * (zone & 3);
    for (i = 0; i < 4; i++) {
        if (CourseSrmData->zones[i].sfx.group != NULL) {
            if (i != zoneIdx) {
                CourseSrmData->zones[i].level *= 0.5f;
            } else {
                CourseSrmData->zones[i].level += 0.5f * (target - CourseSrmData->zones[i].level);
            }
            CourseSrmData->zones[i].sfx.group->volume = CourseSrmData->zones[i].level;
            if (CourseSrmData->zones[i].level < 1.0f) {
                StopSfxLoopGroup(CourseSrmData->zones[i].sfx.group);
            } else {
                ResumeSfxLoopGroup(CourseSrmData->zones[i].sfx.group, 65535.0f * lbl_806912E4);
            }
        }
    }
}

void StopCourseSrmSfxLoopGroups(void) {
    s32 i;

    if (CourseSrmData != NULL) {
        for (i = 0; i < 4; i++) {
            if (CourseSrmData->zones[i].sfx.group != NULL) {
                StopSfxLoopGroup(CourseSrmData->zones[i].sfx.group);
            }
        }
    }
}

void ResumeCourseSrmSfxLoopGroups(void) {
    s32 i;

    if (CourseSrmData != NULL) {
        for (i = 0; i < 4; i++) {
            if (CourseSrmData->zones[i].sfx.group != NULL) {
                ResumeSfxLoopGroup(CourseSrmData->zones[i].sfx.group, 0xFFFFFFFF);
            }
        }
    }
}

void FreeCourseSrmData(void) {
    s32 i;

    if (CourseSrmData != NULL) {
        for (i = 0; i < 4; i++) {
            if (CourseSrmData->zones[i].sfx.group != NULL) {
                FreeDgnGroup(CourseSrmData->zones[i].sfx.group);
            }
            CourseSrmData->zones[i].sfx.group = NULL;
        }
        OSFreeToHeap(__OSCurrHeap, CourseSrmData);
    }
    CourseSrmData = NULL;
}
