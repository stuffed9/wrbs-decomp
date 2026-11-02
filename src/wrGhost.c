#include <dolphin.h>
#include <math.h>
#include <string.h>
#include "placeholder.h"
#include <wr/animal.h>
#include <wr/camera.h>
#include <wr/jetski.h>
#include <wr/qvstruct.h>
#include <wr/replayghost.h>

// The time attack ghost: the player's positions are recorded every 8 frames while racing, and the
// best run is kept as the ghost, a flying animal that replays them.

#define M_PI 3.14159265358979323846

#define TIME_ATTACK 1
#define RACE_STATE 5
#define REPLAY_STATE 8

#define GHOST_MODE_PLAYBACK 2

#define HELICOPTER 72 // animal index

#define GHOST_RECORD_INTERVAL 8
#define GHOST_MAX_FRAMES 0x1C20 // 7200 frames: 4 minutes at 30 fps, so 900 points
#define GHOST_RECORD_SIZE 0x1C28

typedef struct RaceContext {
    u8 unk0[0x190];
    s32 curTotalTimeMs; // 0x190
    u8 unk194[0x2FF - 0x194];
    s8 raceFinished; // 0x2FF
    u8 unk300[0x33C - 0x300];
} RaceContext;

typedef struct Buoy {
    u8 unk0[0x90];
    f32 forwardDirX; // 0x90
    f32 forwardDirZ; // 0x94
    u8 unk98[0x168 - 0x98];
} Buoy;

typedef struct GeomStruct GeomStruct;

typedef struct Scene {
    u8 unk0[0x1C];
    GeomStruct** objectPtrArray; // 0x1C
} Scene;

extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 CourseDifficulty;
extern s16 GameKind_80690fe6;
extern s32 NextGameState;
extern s16 IsDrawingReflection;
extern s16 CurrentWaterLevel;
extern u32 GameStateFrameCounter;
extern s32 ReplayTargetMode;
extern char ReplayCameraSelection;
extern s16 StartFinishBuoyIndex;
extern Buoy RacingLineLap1BuoyArray[];
extern Camera Cameras[];
extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern AnimalDefinition* AnimalDefinitions;
extern QvStruct AnimalQvStructArray[];
extern u32 GXPosMtxIds[];
extern Mtx CurViewMtx;
extern Mtx lbl_8039E134;
extern TEXPalettePtr CurTexPalette;
extern Scene* CurScenePtr;

void GetCubicBezier(Vec* ctrl, Vec* out, f32 t);
f32 CosSmoothstep(f32 x);
void SoundStackPushAtPosition(f32 maxDist, f32 minDist, f32* emitterX, f32* emitterZ, f32* offsetX, f32* offsetZ, u16 sfxId, u32 flags);
void AdvanceQvTexAnim(QvStruct* qv, s32 speed);
void DrawAnimalPart(GeomStruct* part);
void UpdateGhostAnimal(void);
void DrawAnimalModel(s16 animalIdx);
void GetGhostModelViewMtx(Mtx out, s16 idx);

// Bss
static ReplayGhostPoint LoadedReplayGhostData[0x2000 / sizeof(ReplayGhostPoint)];
static ReplayGhostPoint ReplayGhostCurrentData[GHOST_RECORD_SIZE / sizeof(ReplayGhostPoint)];
ReplayGhostAnimal TimeAttackGhost;

// Sdata
s32 IsGhostDataLoadedMaybe = 1;
ReplayGhostPoint* LoadedGhostPoints = LoadedReplayGhostData;
s16 LoadedGhostCourseId = -1;
s16 LoadedGhostWeather = -1;
s16 LoadedGhostDifficulty = -1;
s16 LoadedGhostGameKind = -1;
s32 LoadedGhostTotalTimeMs = 0x7FFFFFFF;

// Sbss, declared in reverse of their address order
s32 NumGhostPoints;
s32 ReplayGhostSmthIdx;
u32 GhostFinishedFrames;
s32 GhostModeMaybe;
s32 TimeAttackFrameCount;
s32 GhostDataFinished;

void ClearLoadedGhost(void) {
    LoadedGhostCourseId = -1;
    LoadedGhostWeather = -1;
    LoadedGhostDifficulty = -1;
    LoadedGhostGameKind = -1;
    GhostModeMaybe = 0;
    NumGhostPoints = 0;
    LoadedGhostTotalTimeMs = 0x7FFFFFFF;
    memset(LoadedGhostPoints, 0, GHOST_RECORD_SIZE);
}

void KeepRecordedGhostAsLoadedGhost(void) {
    s32 i;

    if (GhostDataFinished) {
        GhostModeMaybe = GHOST_MODE_PLAYBACK;
        LoadedGhostTotalTimeMs = RaceContexts[0].curTotalTimeMs;
        for (i = 0; i < ReplayGhostSmthIdx; i++) {
            LoadedGhostPoints[i] = ReplayGhostCurrentData[i];
        }
        NumGhostPoints = ReplayGhostSmthIdx;
        LoadedGhostCourseId = CourseId;
        LoadedGhostDifficulty = CourseDifficulty;
        LoadedGhostWeather = WeatherIndex;
        LoadedGhostGameKind = GameKind_80690fe6;
    }
    GhostDataFinished = 0;
}

void InitTimeAttackGhost(void) {
    if (CourseId == LoadedGhostCourseId && CourseDifficulty == LoadedGhostDifficulty
        && WeatherIndex == LoadedGhostWeather && GameKind_80690fe6 == LoadedGhostGameKind
        && GameKind_80690fe6 == TIME_ATTACK) {
        GhostModeMaybe = GHOST_MODE_PLAYBACK;
    } else {
        GhostModeMaybe = 0;
    }
    TimeAttackFrameCount = -1;
    if (NextGameState == RACE_STATE) {
        GhostDataFinished = 0;
        ReplayGhostSmthIdx = 0;
    }
    TimeAttackGhost.animalIdx = HELICOPTER;
    TimeAttackGhost.field12_0x100 = 0;
    TimeAttackGhost.field13_0x104 = 0;
    TimeAttackGhost.forward.x = JetSkis[0].forwardDir.x;
    TimeAttackGhost.forward.y = JetSkis[0].forwardDir.y;
    TimeAttackGhost.forward.z = JetSkis[0].forwardDir.z;
    TimeAttackGhost.up.x = JetSkis[0].upDir.x;
    TimeAttackGhost.up.y = JetSkis[0].upDir.y;
    TimeAttackGhost.up.z = JetSkis[0].upDir.z;
    // TODO: z uses forwardDir.x like the original asm (probably a typo of the developers)
    TimeAttackGhost.pos.x = TimeAttackGhost.prevPos.x =
        JetSkis[0].position.x + 50.0f * JetSkis[0].leftDir.x - 30.0f * JetSkis[0].forwardDir.x;
    TimeAttackGhost.pos.y = TimeAttackGhost.prevPos.y = 50.0f + JetSkis[0].position.y;
    TimeAttackGhost.pos.z = TimeAttackGhost.prevPos.z =
        JetSkis[0].position.z + 50.0f * JetSkis[0].leftDir.z - 30.0f * JetSkis[0].forwardDir.x;
    TimeAttackGhost.vel.z = 0.0f;
    TimeAttackGhost.vel.y = 0.0f;
    TimeAttackGhost.vel.x = 0.0f;
    TimeAttackGhost.matColor.a = 255;
    TimeAttackGhost.matColor.b = 255;
    TimeAttackGhost.matColor.g = 255;
    TimeAttackGhost.matColor.r = 255;
    if (GhostModeMaybe == GHOST_MODE_PLAYBACK && IsGhostDataLoadedMaybe) {
        SoundStackPushAtPosition(6000.0f, 2000.0f, &TimeAttackGhost.pos.x, &TimeAttackGhost.pos.z,
                                 &TimeAttackGhost.vel.x, &TimeAttackGhost.vel.z, 199, 0);
    }
}

void UpdateTimeAttackGhost(void) {
    PAD_STACK(8);

    if ((NextGameState != RACE_STATE && NextGameState != REPLAY_STATE) || GameKind_80690fe6 != TIME_ATTACK) {
        return;
    }
    TimeAttackFrameCount++;
    if (NextGameState == RACE_STATE) {
        if (TimeAttackFrameCount <= GHOST_MAX_FRAMES && TimeAttackFrameCount % GHOST_RECORD_INTERVAL == 0
            && !GhostDataFinished) {
            ReplayGhostCurrentData[ReplayGhostSmthIdx].diveState = JetSkis[0].diveState;
            ReplayGhostCurrentData[ReplayGhostSmthIdx].posX = JetSkis[0].position.x;
            ReplayGhostCurrentData[ReplayGhostSmthIdx].posY = JetSkis[0].position.y;
            ReplayGhostCurrentData[ReplayGhostSmthIdx].posZ = JetSkis[0].position.z;
            ReplayGhostSmthIdx++;
        }
        if (RaceContexts[0].raceFinished && TimeAttackFrameCount <= GHOST_MAX_FRAMES) {
            GhostDataFinished = 1;
        }
    }
    UpdateGhostAnimal();
}

// TODO: registers differ: the pointers to forward.x and forward.z, to up and to stuntState are in other
// callee-saved registers, and the clamped scale is in f5. The frame is only right with unknown padding
// (`_`) that sits between side and rot.
void UpdateGhostAnimal(void) {
    Vec tmp;
    Vec dir;
    Vec up;
    Vec side;
    u8 _[0x4C];
    Mtx rot;
    s32 i;
    f32 len;
    f32 t;
    f32 scale;
    f32 dot;
    f32 x1;
    f32 y1;
    f32 z1;
    f32 x2;
    f32 y2;
    f32 z2;

    if ((NextGameState != RACE_STATE && NextGameState != REPLAY_STATE) || GhostModeMaybe != GHOST_MODE_PLAYBACK
        || !IsGhostDataLoadedMaybe) {
        return;
    }
    AdvanceQvTexAnim(&AnimalQvStructArray[TimeAttackGhost.animalIdx], 16);
    t = 0.5f * ((TimeAttackFrameCount % GHOST_RECORD_INTERVAL + 1) / 8.0f);
    if (TimeAttackFrameCount % GHOST_RECORD_INTERVAL == 0) {
        i = TimeAttackFrameCount / GHOST_RECORD_INTERVAL;
        if (i + 2 < NumGhostPoints) {
            GhostFinishedFrames = 0;
            x1 = LoadedGhostPoints[i + 1].posX;
            y1 = LoadedGhostPoints[i + 1].posY;
            z1 = LoadedGhostPoints[i + 1].posZ;
            if (LoadedGhostPoints[i + 1].posY > 40.0f + CurrentWaterLevel) {
                y1 += 40.0f;
            } else {
                y1 = 70.0f + CurrentWaterLevel;
            }
            x2 = LoadedGhostPoints[i + 2].posX;
            y2 = LoadedGhostPoints[i + 2].posY;
            z2 = LoadedGhostPoints[i + 2].posZ;
            if (LoadedGhostPoints[i + 2].posY > 40.0f + CurrentWaterLevel) {
                y2 += 40.0f;
            } else {
                y2 = 70.0f + CurrentWaterLevel;
            }
            TimeAttackGhost.bezierCtrlPoints[0] = TimeAttackGhost.pos;
            TimeAttackGhost.bezierCtrlPoints[1].x =
                TimeAttackGhost.bezierCtrlPoints[0].x + 2.0f * (8.0f * TimeAttackGhost.vel.x) / 3.0f;
            TimeAttackGhost.bezierCtrlPoints[1].y =
                TimeAttackGhost.bezierCtrlPoints[0].y + 2.0f * (8.0f * TimeAttackGhost.vel.y) / 3.0f;
            TimeAttackGhost.bezierCtrlPoints[1].z =
                TimeAttackGhost.bezierCtrlPoints[0].z + 2.0f * (8.0f * TimeAttackGhost.vel.z) / 3.0f;
            TimeAttackGhost.bezierCtrlPoints[3].x = x2;
            TimeAttackGhost.bezierCtrlPoints[3].y = y2;
            TimeAttackGhost.bezierCtrlPoints[3].z = z2;
            TimeAttackGhost.bezierCtrlPoints[2].x =
                TimeAttackGhost.bezierCtrlPoints[3].x + 2.0f * (8.0f * ((x1 - x2) / 8.0f)) / 3.0f;
            TimeAttackGhost.bezierCtrlPoints[2].y =
                TimeAttackGhost.bezierCtrlPoints[3].y + 2.0f * (8.0f * ((y1 - y2) / 8.0f)) / 3.0f;
            TimeAttackGhost.bezierCtrlPoints[2].z =
                TimeAttackGhost.bezierCtrlPoints[3].z + 2.0f * (8.0f * ((z1 - z2) / 8.0f)) / 3.0f;
        } else if (GhostFinishedFrames == 0) {
            GhostFinishedFrames = 1;
        }
        if (TimeAttackGhost.stuntState == 0) {
            if (LoadedGhostPoints[i].diveState != 0) {
                TimeAttackGhost.stuntState = LoadedGhostPoints[i].diveState;
                TimeAttackGhost.stuntProgress = 0.0f;
            }
        }
    }
    TimeAttackGhost.prevPos = TimeAttackGhost.pos;
    if (GhostFinishedFrames == 0) {
        GetCubicBezier(TimeAttackGhost.bezierCtrlPoints, &TimeAttackGhost.pos, t);
    } else {
        if (GhostFinishedFrames <= 30) {
            len = sqrtf(TimeAttackGhost.vel.x * TimeAttackGhost.vel.x + TimeAttackGhost.vel.z * TimeAttackGhost.vel.z);
            if (len != 0.0f) {
                TimeAttackGhost.vel.x /= len;
                TimeAttackGhost.vel.z /= len;
            }
            TimeAttackGhost.vel.x +=
                GhostFinishedFrames * (RacingLineLap1BuoyArray[StartFinishBuoyIndex].forwardDirX - TimeAttackGhost.vel.x) / 30.0f;
            TimeAttackGhost.vel.z +=
                GhostFinishedFrames * (RacingLineLap1BuoyArray[StartFinishBuoyIndex].forwardDirZ - TimeAttackGhost.vel.z) / 30.0f;
            TimeAttackGhost.vel.x *= len;
            TimeAttackGhost.vel.z *= len;
        }
        TimeAttackGhost.vel.x *= 0.97f;
        TimeAttackGhost.vel.z *= 0.97f;
        TimeAttackGhost.pos.x += TimeAttackGhost.vel.x;
        TimeAttackGhost.pos.y += 0.5f * sinf(2.0f * (3.14159f * ((GameStateFrameCounter & 31) / 31.0f)));
        TimeAttackGhost.pos.z += TimeAttackGhost.vel.z;
        GhostFinishedFrames++;
    }
    TimeAttackGhost.vel.x = TimeAttackGhost.pos.x - TimeAttackGhost.prevPos.x;
    TimeAttackGhost.vel.y = TimeAttackGhost.pos.y - TimeAttackGhost.prevPos.y;
    TimeAttackGhost.vel.z = TimeAttackGhost.pos.z - TimeAttackGhost.prevPos.z;
    scale = TimeAttackGhost.vel.x * TimeAttackGhost.vel.x + TimeAttackGhost.vel.z * TimeAttackGhost.vel.z;
    tmp = TimeAttackGhost.vel;
    if (tmp.x >= -0.2f && tmp.x <= 0.2f && tmp.z >= -0.2f && tmp.z <= 0.2f) {
        tmp.x = TimeAttackGhost.forward.x;
        tmp.z = TimeAttackGhost.forward.z;
    }
    dir.x = tmp.x;
    dir.z = tmp.z;
    dir.y = 0.007f * -scale;
    len = sqrtf(dir.x * dir.x + dir.y * dir.y + dir.z * dir.z);
    dir.x /= len;
    dir.y /= len;
    dir.z /= len;
    up.y = 1.0f;
    len = sqrtf(dir.x * dir.x + dir.z * dir.z);
    dot = sqrtf(TimeAttackGhost.forward.x * TimeAttackGhost.forward.x + TimeAttackGhost.forward.z * TimeAttackGhost.forward.z);
    scale = scale / 1600.0f;
    scale = scale < 0.3f ? 0.3f : scale;
    up.x = scale * (10.0f * (dir.x / len - TimeAttackGhost.forward.x / dot));
    up.z = scale * (10.0f * (dir.z / len - TimeAttackGhost.forward.z / dot));
    PSVECCrossProduct(&up, &dir, &side);
    len = sqrtf(side.x * side.x + side.y * side.y + side.z * side.z);
    side.x /= len;
    side.y /= len;
    side.z /= len;
    PSVECCrossProduct(&dir, &side, &up);
    dir.x = TimeAttackGhost.forward.x + 0.1f * (dir.x - TimeAttackGhost.forward.x);
    dir.y = TimeAttackGhost.forward.y + 0.1f * (dir.y - TimeAttackGhost.forward.y);
    dir.z = TimeAttackGhost.forward.z + 0.1f * (dir.z - TimeAttackGhost.forward.z);
    len = sqrtf(dir.x * dir.x + dir.y * dir.y + dir.z * dir.z);
    dir.x /= len;
    dir.y /= len;
    dir.z /= len;
    up.x = TimeAttackGhost.up.x + 0.1f * (up.x - TimeAttackGhost.up.x);
    up.y = TimeAttackGhost.up.y + 0.1f * (up.y - TimeAttackGhost.up.y);
    up.z = TimeAttackGhost.up.z + 0.1f * (up.z - TimeAttackGhost.up.z);
    PSVECCrossProduct(&up, &dir, &side);
    len = sqrtf(side.x * side.x + side.y * side.y + side.z * side.z);
    side.x /= len;
    side.y /= len;
    side.z /= len;
    PSVECCrossProduct(&dir, &side, &up);
    TimeAttackGhost.forward = dir;
    TimeAttackGhost.up = up;
    TimeAttackGhost.modelMtx[0][0] = side.x;
    TimeAttackGhost.modelMtx[0][1] = up.x;
    TimeAttackGhost.modelMtx[0][2] = dir.x;
    TimeAttackGhost.modelMtx[0][3] = TimeAttackGhost.pos.x;
    TimeAttackGhost.modelMtx[1][0] = side.y;
    TimeAttackGhost.modelMtx[1][1] = up.y;
    TimeAttackGhost.modelMtx[1][2] = dir.y;
    TimeAttackGhost.modelMtx[1][3] = TimeAttackGhost.pos.y;
    TimeAttackGhost.modelMtx[2][0] = side.z;
    TimeAttackGhost.modelMtx[2][1] = up.z;
    TimeAttackGhost.modelMtx[2][2] = dir.z;
    TimeAttackGhost.modelMtx[2][3] = TimeAttackGhost.pos.z;
    if (TimeAttackGhost.stuntState != 0) {
        switch (TimeAttackGhost.stuntState) {
        case 2:
            TimeAttackGhost.stuntProgress += 1.0f / 36;
            MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * -CosSmoothstep(TimeAttackGhost.stuntProgress)));
            PSMTXConcat(TimeAttackGhost.modelMtx, rot, TimeAttackGhost.modelMtx);
            break;
        case 1:
            TimeAttackGhost.stuntProgress += 1.0f / 36;
            MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * CosSmoothstep(TimeAttackGhost.stuntProgress)));
            PSMTXConcat(TimeAttackGhost.modelMtx, rot, TimeAttackGhost.modelMtx);
            break;
        case 4:
            TimeAttackGhost.stuntProgress += 1.0f / 24;
            MTXRotRad(rot, 'x', (f32)(M_PI / 180.0) * (360.0f * -CosSmoothstep(TimeAttackGhost.stuntProgress)));
            PSMTXConcat(TimeAttackGhost.modelMtx, rot, TimeAttackGhost.modelMtx);
            break;
        default:
            TimeAttackGhost.stuntProgress = 0.0f;
            TimeAttackGhost.stuntState = 0;
            break;
        }
        if (TimeAttackGhost.stuntProgress >= 1.0f) {
            TimeAttackGhost.stuntProgress = 0.0f;
            TimeAttackGhost.stuntState = 0;
        }
    }
    tmp.x = TimeAttackGhost.pos.x - Cameras[0].camPos.x;
    tmp.y = TimeAttackGhost.pos.y - Cameras[0].camPos.y;
    tmp.z = TimeAttackGhost.pos.z - Cameras[0].camPos.z;
    dot = tmp.x * Cameras[0].camForward.x + tmp.y * Cameras[0].camForward.y + tmp.z * Cameras[0].camForward.z;
    if (dot < 3.0f || (ReplayTargetMode == 7 && ReplayCameraSelection == 1)) {
        TimeAttackGhost.hidden = -1;
    } else {
        TimeAttackGhost.hidden = 0;
    }
    if (NextGameState != REPLAY_STATE) {
        f32 alpha = (dot - 5.0f) / 200.0f;
        if (alpha < 0.0f) {
            alpha = 0.0f;
        } else if (alpha > 1.0f) {
            alpha = 1.0f;
        }
        TimeAttackGhost.matColor.a = 255.0f * alpha;
    } else {
        TimeAttackGhost.matColor.a = 255;
    }
}

void DrawTimeAttackGhost(void) {
    if ((NextGameState != RACE_STATE && NextGameState != REPLAY_STATE) || GhostModeMaybe != GHOST_MODE_PLAYBACK
        || !IsGhostDataLoadedMaybe || TimeAttackGhost.hidden == -1) {
        return;
    }
    if (IsDrawingReflection) {
        PSMTXConcat(lbl_8039E134, TimeAttackGhost.modelMtx, TimeAttackGhost.modelViewMtxReflection);
    } else {
        PSMTXConcat(CurViewMtx, TimeAttackGhost.modelMtx, TimeAttackGhost.modelViewMtx);
    }
    GXSetNumChans(1);
    GXSetCullMode(GX_CULL_BACK);
    GXSetChanCtrl(GX_COLOR0, GX_DISABLE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_DISABLE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, TimeAttackGhost.matColor);
    DrawAnimalModel(TimeAttackGhost.animalIdx);
    GXSetCullMode(GX_CULL_FRONT);
}

// TODO: registers differ. The original computes numMtxs / 10 twice from one mulhw, loads the scene
// pointer a second time for CurScenePtr, and keeps one more value live in the batch loop (r24/r25 for count).
void DrawAnimalModel(s16 animalIdx) {
    Mtx mtx;
    s16 numMtxs = AnimalDefinitions[animalIdx].numMtxs_0xa;
    Scene* scene = AnimalQvStructArray[animalIdx].scenePtr;
    s16 i;
    s16 j;
    s16 numBatches;
    s16 quot;
    s16 remainder;
    s16 count;
    s16 start;

    CurTexPalette = AnimalQvStructArray[animalIdx].texPalette;
    CurScenePtr = AnimalQvStructArray[animalIdx].scenePtr;
    if (numMtxs > 10) {
        remainder = numMtxs % 10;
        quot = numMtxs / 10;
        numBatches = remainder != 0 ? quot + 1 : quot;
        count = 10;
        start = 0;
        for (i = 0; i < numBatches; i++) {
            count = (i == numBatches - 1) ? remainder : count;
            for (j = 0; j < count; j++) {
                GetGhostModelViewMtx(mtx, start + j);
                GXLoadPosMtxImm(mtx, GXPosMtxIds[j]);
            }
            for (j = 0; j < count; j++) {
                DrawAnimalPart(scene->objectPtrArray[start + j]);
            }
            start += 10;
        }
    } else {
        for (i = 0; i < numMtxs; i++) {
            GetGhostModelViewMtx(mtx, i);
            GXLoadPosMtxImm(mtx, GXPosMtxIds[i]);
        }
        for (i = 0; i < numMtxs; i++) {
            DrawAnimalPart(scene->objectPtrArray[i]);
        }
    }
}

void GetGhostModelViewMtx(Mtx out, s16 idx) {
    if (IsDrawingReflection) {
        PSMTXCopy(TimeAttackGhost.modelViewMtxReflection, out);
    } else {
        PSMTXCopy(TimeAttackGhost.modelViewMtx, out);
    }
}
