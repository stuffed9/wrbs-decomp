#include "types.h"
#include "placeholder.h"
#include <dolphin.h>
#include <libc/math.h>
#include <stdlib.h>
#include <string.h>
#include <wr/animal.h>
#include <wr/course.h>
#include <wr/coursecollision.h>
#include <wr/editMesh.h>
#include <wr/coursefiles.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/gamestate.h>
#include <wr/jetski.h>
#include <wr/macros.h>
#include <wr/wrMath.h>
#include <wr/particle.h>
#include <wr/quickview.h>
#include <wr/racecontext.h>
#include <wr/qvstruct.h>
#include <wr/rideranim.h>
#include <wr/scene.h>
#include <wr/wrAnimal.h>
#include <wr/wrCollision.h>
#include <wr/wrCourseCull.h>
#include <wr/wrEffects.h>
#include <wr/wrMain.h>
#include <wr/wrSetCourse.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrSpatialSound.h>

#define MAX_ANIMAL_TYPES 80
#define MAX_ANIMALS 75
#define MAX_ANIMAL_OBBS 75
#define MAX_ANIMAL_PRISMS 128

extern volatile OSHeapHandle __OSCurrHeap;

extern Mtx CurViewMtx;
extern Mtx WaterReflectionViewMtx; // the view matrix of reflections
extern s16 PlayerWindowToRender;
extern Camera Cameras[];
extern GXColor WhiteColor;
extern u32 GXPosMtxIds[];
extern QvStruct* CurQvStruct;
extern TEXPalettePtr CurTexPalette;
extern Scene* CurScenePtr;
extern f32 SinTable[4096];

extern AnimalDefinition* AnimalDefinitions;
extern s16 AnimalTypes;
extern s16 NumAnimals;
extern Scene* ScenePointer;
extern GeomStruct* ObjectPointer;
extern u32 AnimalsAllFileSize; // the size of Animal/Animals.all
extern JetSki JetSkis[];
extern s16 NumAnimalOBBs;
extern s16 NumAnimalPrisms;
extern u8 AnyAnimalOBBIsRamp;
extern s32 AnimalFrameCounter;
extern s16 AnimalRefPlayerIdx;
extern f32 AnimalRefPlayerPosX;
extern f32 AnimalRefPlayerPosY;
extern f32 AnimalRefPlayerPosZ;
extern f32 AnimalRefPlayerDirX;
extern f32 AnimalRefPlayerDirY;
extern f32 AnimalRefPlayerDirZ;
extern f32 AnimalRefPlayerSpeed;
extern f32 AnimalRefPlayerMaxSpeed;
// AnimalTargetX to TutDolphinDist are scratch globals that the update functions reuse for other values;
// the names are their most common use.
extern f32 AnimalTargetX; // the point that the animal steers to
extern f32 AnimalTargetY;
extern f32 AnimalTargetZ;
extern u8 PitCrewVoiceEnabledMaybe;
extern f32 AnimalHeadingDelta;
extern f32 AnimalMoveSpeed; // the new horizontal speed, eased toward the target speed
extern f32 AnimalCurSpeed; // the horizontal speed before this frame
extern f32 TutDolphinSpeedScale; // the tutorial dolphin's speed, as a fraction of the player's max speed
extern f32 TutDolphinDist; // from the tutorial dolphin to the player or its target
extern f32 AnimalWaterHeight;
extern RaceContext RaceContexts[];
extern s32 RaceMusicActive;
extern f32 AnimalRefPlayerVelX;
extern f32 AnimalRefPlayerVelY;
extern f32 AnimalRefPlayerVelZ;
extern f32 AnimalRefPlayerInitPosX;
extern f32 AnimalRefPlayerInitPosY;
extern f32 AnimalRefPlayerInitPosZ;
extern s16 KeepCourseDataLoadedMaybe;
extern s32 NextGameState;
extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 GameKind_80690fe6;
extern AnimalBuoy* LoadedAnimalBuoys;
extern s16 NumLoadedAnimalBuoys;
extern s16 NumTutDolphinAnimals;
extern s16 NumHumanPlayers;
extern s32 NumCharactersInRace;
extern void* AnimalBuoyBufferMaybe; // never allocated; FreeAnimals frees it before clearing LoadedAnimalBuoys
extern s32 TutDolphinLaps; // laps of the buoy path since the dolphin last lost the player; at 3, 5, 7 a follower joins
extern s32 NumTutDolphinFollowers; // the number of tutorial dolphins that follow the leader
extern s16 NumOrcaFollowers; // the number of orcas that follow each leader; never written, so always 0
extern CourseFiles CourseVariantFiles[10][21];
extern s16 CurrentWaterLevel;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
void CreateWake(s32 x, s32 z, s32 radius, s32 radiusSpeed, s32 frames, s32 waveHeight, s32 waveLength);

// A circle on the XZ plane, with its radius squared
typedef struct CircleXZ {
    f32 radiusSq; // 0x0
    f32 x; // 0x4
    f32 z; // 0x8
} CircleXZ;

// .data and the first object of .rodata
#include "wrAnimalData.h"

// .bss: the statics come first, then the globals by first use
static u8 AnimalTypeCounts[MAX_ANIMAL_TYPES + 1]; // the last one counts the unknown types
static u8 lbl_805A4EC4[0x3C]; // TODO: fabricated, fills the gap up to AnimalViewMtx
static Mtx AnimalViewMtx; // the view matrix times the animal's matrix
static Mtx AnimalBoneMtx; // the matrix of a part, relative to the animal
static Mtx AnimalReflectionViewMtx; // the reflection view matrix times the animal's matrix
AnimalStruct Animals[MAX_ANIMALS];
WorldOBB AnimalOBBs[MAX_ANIMAL_OBBS];
AnimalPrism AnimalPrisms[MAX_ANIMAL_PRISMS];
FileContents AnimalFileContents[MAX_ANIMAL_TYPES];
DVDFileInfo AnimalsAllFileInfos[MAX_ANIMAL_TYPES];
FileContents AnimalsAllEntryTable[MAX_ANIMAL_TYPES];
QvStruct AnimalQvStructArray[MAX_ANIMAL_TYPES];

void InitAnimalsFromAnimalBuoys(void);
void CountCourseAnimalBuoys(void);
void FreeAnimalAnimTables(void);
void UpdateAnimalMtx(AnimalStruct* animal);
void UpdateDolphinAnimal(s32 idx);
void UpdateDolphinAnimMatrices(s32 idx);
void UpdateOrcaAnimal(s32 idx);
void UpdateAnimalCullingAndMatrices_PointCull(s32 idx);
void UpdateYellowHeliAnimal(s32 idx);
void UpdatePenguinAnimal(s32 idx);
void UpdatePenguinCullingAndMatrices(s32 idx);
void UpdateBirdAnimal(s32 idx);
void UpdateAnimalCullingAndAnimMatrices(s32 idx);
void UpdateFishAnimal(s32 idx);
void UpdateFishCullingAndMatrices(s32 idx);
void UpdateYellowHeliCullingAndMatrices(s32 idx);
void SnapAnimalsToWaterMaybe(void);
void AllocateAnimalMatrixMemory(void);
void DrawAnimal(s16 idx);
void DrawAnimalReflection(s16 idx);
void UpdateAnimalBuoyancy(AnimalStruct* animal);
void AnimalFollowBuoyPath(s32 idx, f32 arrivalRadius);
void UpdateDolphinBehavior(s32 idx);
void UpdateOrcaBehavior(s32 idx);
void UpdatePenguinAnimFromState(s32 idx);
void UpdateYellowHeliAltitude(s32 idx);
void UpdateObjectAnimal(s32 idx);
f32 Vec2ToAngleDeg(f32 x, f32 z);
BOOL IsTutDolphinInBlockedArea(s32 idx);
void UpdateAnimalLookAt(AnimalStruct* animal);
void UpdateAnimalOBBs(AnimalStruct* animal);
void UpdateAnimalPrisms(AnimalStruct* animal);
void UpdateTutDolphinAnimal(s32 idx);
void UpdateDefaultAnimal(s32 idx);
void UpdateAnimalCullingAndMatrices_AABBCull(s32 idx);
void RegisterAnimalOBBs(AnimalStruct* animal);
void RegisterAnimalPrisms(AnimalStruct* animal);
void InitDefaultAnimal(s16 buoyIdx);
void InitObjectAnimal(s16 buoyIdx);
void InitTutDolphinAnimal(s16 buoyIdx);
void InitFishAnimal(s16 buoyIdx);
void InitBirdAnimal(s16 buoyIdx);
void InitPenguinAnimal(s16 buoyIdx);
void InitYellowHeliAnimal(s16 buoyIdx);
void InitOrcaAnimal(s16 buoyIdx);
void InitDolphinAnimal(s16 buoyIdx);
void LoadAnimalAnimation(AnimalDefinition* def, s16 animIdx, u8* file);
void VerifyQuickViewScene(QvStruct* qv);

void ResetAnimals(void) {
    AnimalStruct* animal;
    s32 i;
    PAD_STACK(0x10);

    for (i = 0; i < MAX_ANIMALS; i++) {
        animal = &Animals[i];
        animal->type = -1;
        animal->upMaybe.x = animal->upMaybe.y = animal->upMaybe.z = 0.0f;
        animal->forwardMaybe.x = animal->forwardMaybe.y = animal->forwardMaybe.z = 0.0f;
        animal->velocity.x = animal->velocity.y = animal->velocity.z = 0.0f;
        animal->targetOffsetMaybe.x = animal->targetOffsetMaybe.y = animal->targetOffsetMaybe.z = 0.0f;
        animal->position.x = animal->position.y = animal->position.z = 0.0f;
        animal->floatMode = 0;
        animal->scale = 1.0f;
        animal->targetSpeed = 0.0f;
        animal->samplePoint1.x = animal->samplePoint1.y = animal->samplePoint1.z = 0.0f;
        animal->samplePoint2.x = animal->samplePoint2.y = animal->samplePoint2.z = 0.0f;
        animal->samplePoint3.x = animal->samplePoint3.y = animal->samplePoint3.z = 0.0f;
        animal->samplePoint1VelY = animal->samplePoint2VelY = animal->samplePoint3VelY = 0.0f;
        animal->state = animal->stateTimer = 0;
        animal->animIdx = animal->animFrame = 0;
        animal->splashFrame = -1;
        animal->pitch = animal->yaw = animal->roll = 0.0f;
        animal->curBuoyIdx = animal->nextBuoyIdx = 0;
        animal->triggerRadius = animal->field30_0xa6 = animal->field31_0xa8 = animal->field32_0xaa = 0;
        animal->animChangeStateMaybe = 0;
        animal->numParts = 0;
        animal->updateFunc = NULL;
        animal->cullAndMatricesFunc = NULL;
        animal->visibilityPerPlayer[0] = -1;
        animal->visibilityPerPlayer[1] = -1;
        animal->visibilityPerPlayer[2] = -1;
        animal->visibilityPerPlayer[3] = -1;
        animal->reflectLODmode = 0;
        animal->minLap = 0;
        animal->collisionType = 0;
        animal->obbOutIdx = animal->numOBBs = 0;
        animal->obbList = NULL;
        animal->prismOutIdx = animal->numPrisms = 0;
        animal->prismList = NULL;
        PSMTXIdentity(animal->mtx);
    }
    NumAnimalOBBs = 0;
    memset(AnimalOBBs, 0, sizeof(AnimalOBBs));
    NumAnimalPrisms = 0;
    memset(AnimalPrisms, 0, sizeof(AnimalPrisms));
    AnyAnimalOBBIsRamp = 0;
}

void CountAnimalTypes(void) {
    AnimalDefinition* def;

    AnimalDefinitions = AnimalDefinitionArray;
    AnimalTypes = 0;
    def = AnimalDefinitions;
    while (def->numMtxs_0xa != -1 && def->field2_0xc != -1) {
        def++;
        AnimalTypes++;
        if (AnimalTypes >= MAX_ANIMAL_TYPES) {
            OSReport("Reached MAX_ANIMAL_TYPES (%d)\n", AnimalTypes);
            return;
        }
    }
}

void InitAnimals(void) {
    AnimalFrameCounter = 0;
    AnimalRefPlayerPosX = JetSkis[0].position.x;
    AnimalRefPlayerPosY = JetSkis[0].position.y;
    AnimalRefPlayerPosZ = JetSkis[0].position.z;
    AnimalRefPlayerDirX = JetSkis[0].hullMoveDir.x;
    AnimalRefPlayerDirY = JetSkis[0].hullMoveDir.y;
    AnimalRefPlayerDirZ = JetSkis[0].hullMoveDir.z;
    AnimalRefPlayerVelX = AnimalRefPlayerVelY = AnimalRefPlayerVelZ = 0.0f;
    AnimalRefPlayerInitPosX = AnimalRefPlayerPosX;
    AnimalRefPlayerInitPosY = AnimalRefPlayerPosY;
    AnimalRefPlayerInitPosZ = AnimalRefPlayerPosZ;
    AnimalRefPlayerSpeed = sqrtf(AnimalRefPlayerVelX * AnimalRefPlayerVelX + AnimalRefPlayerVelZ * AnimalRefPlayerVelZ);
    AnimalRefPlayerMaxSpeed = 30.0f;
    AnimalRefPlayerIdx = 0;
    ResetAnimals();
    InitAnimalsFromAnimalBuoys();
    SnapAnimalsToWaterMaybe();
    if (KeepCourseDataLoadedMaybe == 0) {
        AllocateAnimalMatrixMemory();
    }
}

void InitAnimalsFromAnimalBuoys(void) {
    static f32 sheepSound[3] = { -2021.18f, -6354.531f, 0.0f }; // x, z, and a zero velocity
    AnimalBuoy* buoy;
    s16 i;

    NumTutDolphinAnimals = NumAnimals = 0;
    for (i = 0; i < NumLoadedAnimalBuoys; i++) {
        buoy = &LoadedAnimalBuoys[i];
        switch (buoy->type) {
        case TUT_DOLPHIN:
            NumTutDolphinAnimals++;
            InitTutDolphinAnimal(i);
            break;
        case DOLPHIN:
            InitDolphinAnimal(i);
            break;
        case ORCA:
            InitOrcaAnimal(i);
            break;
        case YELLOW_HELICOPTER:
            InitYellowHeliAnimal(i);
            break;
        case PENGUIN:
            InitPenguinAnimal(i);
            break;
        case DUCK:
        case SEAGULL:
        case PIGEON:
            InitBirdAnimal(i);
            break;
        case ORANGE_FISH:
        case YELLOW_FISH:
        case BLUE_YELLOW_FISH:
        case TROUT:
        case 11:
            InitFishAnimal(i);
            break;
        case LAKE_FALLING_TREE:
        case 15:
        case 16:
        case 17:
        case ICEBERG_HARD:
        case ICEBERG_HARD_2:
        case HARBOR_FALLING_CRATE:
        case FOLLOWER_TROUT:
        case 50:
        case SLIDING_PENGUIN:
        case SWORDFISH:
        case ICEBERG_NORMAL:
        case 68:
        case 69:
        case ICEBERG_HARD_STORMY_2:
        case ICEBERG_HARD_STORMY_1:
            InitObjectAnimal(i);
            break;
        default:
            if (buoy->type >= AnimalTypes) {
                OSReport("InitAnimalsFromAnimalBuoys : Unknown Animal Type %d\n", buoy->type);
            } else {
                InitDefaultAnimal(i);
                if (buoy->type == SHEEP) {
                    SoundStackPushAtPosition(3400.0f, 1200.0f, &sheepSound[0], &sheepSound[1], &sheepSound[2],
                                             &sheepSound[2], 0xDE, 0x10);
                }
            }
            break;
        }
    }
    if (NumAnimals > MAX_ANIMALS) {
        OSReport("!!! TOO MANY ANIMALS !!! (max %d : %d)\n", MAX_ANIMALS, NumAnimals);
        OSPanic("wrAnimal.c", 715, "InitAnimalsFromAnimalBuoys\n");
    }
}

void InitTutDolphinAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;
    s16 i;
    s16 leaderIdx;
    s16 j;

    TutDolphinLaps = 0;
    if (buoy->count > 0) {
        animal = &Animals[NumAnimals];
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        animal->type = buoy->type;
        animal->field27_0xa0 = 0xFF;
        animal->floatMode = 5;
        animal->scale = 2.0f;
        animal->visibilityPerPlayer[0] = 0;
        animal->visibilityPerPlayer[1] = 0;
        animal->visibilityPerPlayer[2] = 0;
        animal->visibilityPerPlayer[3] = 0;
        animal->velocity.x = animal->velocity.y = animal->velocity.z = 0.0f;
        animal->roll = 0.0f;
        animal->field20_0x80 = animal->position.x = buoy->initPosition.x;
        animal->field21_0x84 = animal->position.y = buoy->initPosition.y;
        animal->field22_0x88 = animal->position.z = buoy->initPosition.z;
        animal->state = buoy->animIdx;
        animal->stateTimer = 0;
        animal->animIdx = 0;
        animal->animFrame = 0;
        animal->yaw = buoy->initYAngle;
        animal->triggerRadius = buoy->triggerRadius;
        animal->updateFunc = UpdateTutDolphinAnimal;
        animal->cullAndMatricesFunc = UpdateDolphinAnimMatrices;
        leaderIdx = NumAnimals;
        UpdateAnimalMtx(animal);
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        animal->collisionType = AnimalDefinitions[animal->type].collisionType;
        animal->sphereRadius = AnimalDefinitions[animal->type].field10_0x1e;
        if (animal->collisionType == 1) {
            RegisterAnimalOBBs(animal);
        }
        NumAnimals++;
        for (i = 0; i <= 3; i++) {
            animal = &Animals[NumAnimals];
            animal->type = NumTutDolphinFollowers >= i + 1 ? TUT_DOLPHIN : animal->type;
            for (j = 0; j < 4; j++) {
                animal->visibilityPerPlayer[j] = NumTutDolphinFollowers >= i + 1 ? 0 : -1;
            }
            animal->field27_0xa0 = leaderIdx;
            animal->floatMode = 5;
            animal->velocity.x = animal->velocity.y = animal->velocity.z = 0.0f;
            animal->roll = 0.0f;
            animal->scale = 1.5f;
            animal->curBuoyIdx = Animals[leaderIdx].curBuoyIdx;
            animal->nextBuoyIdx = Animals[leaderIdx].nextBuoyIdx;
            animal->field20_0x80 = animal->position.x = Animals[leaderIdx].position.x;
            animal->field21_0x84 = animal->position.y = Animals[leaderIdx].position.y;
            animal->field22_0x88 = animal->position.z = Animals[leaderIdx].position.z;
            animal->state = 6;
            animal->stateTimer = 20;
            animal->yaw = buoy->initYAngle;
            animal->triggerRadius = buoy->triggerRadius;
            animal->updateFunc = UpdateTutDolphinAnimal;
            animal->cullAndMatricesFunc = UpdateDolphinAnimMatrices;
            animal->animIdx = 1;
            UpdateAnimalMtx(animal);
            animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
            NumAnimals++;
        }
    }
}

void InitDolphinAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;
    s16 i;

    for (i = 0; i < buoy->count; i++) {
        animal = &Animals[NumAnimals];
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        animal->type = buoy->type;
        animal->visibilityPerPlayer[0] = 0;
        animal->visibilityPerPlayer[1] = 0;
        animal->visibilityPerPlayer[2] = 0;
        animal->visibilityPerPlayer[3] = 0;
        animal->position.x = buoy->initPosition.x;
        animal->position.y = buoy->initPosition.y;
        // TODO: the product is converted as unsigned; the other anotherRand() masks in this file are signed
        animal->position.z = buoy->initPosition.z + i * (anotherRand() & 500U);
        animal->floatMode = 0;
        animal->targetSpeed = buoy->speed;
        animal->scale = 1.5f;
        animal->triggerRadius = buoy->triggerRadius;
        animal->updateFunc = UpdateDolphinAnimal;
        animal->cullAndMatricesFunc = UpdateDolphinAnimMatrices;
        UpdateAnimalMtx(animal);
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        NumAnimals++;
    }
}

void InitOrcaAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;
    s16 leaderIdx;
    s16 i;

    if (buoy->count > 0) {
        animal = &Animals[NumAnimals];
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        animal->type = buoy->type;
        animal->field27_0xa0 = 0xFF;
        animal->floatMode = 0;
        animal->scale = 1.0f;
        animal->state = buoy->animIdx;
        animal->position.x = buoy->initPosition.x;
        animal->position.y = buoy->initPosition.y;
        animal->position.z = buoy->initPosition.z;
        animal->yaw = buoy->initYAngle;
        animal->targetSpeed = buoy->speed;
        animal->triggerRadius = buoy->triggerRadius;
        animal->animIdx = 2;
        animal->updateFunc = UpdateOrcaAnimal;
        animal->cullAndMatricesFunc = UpdateAnimalCullingAndMatrices_PointCull;
        animal->splashFrame = AnimalDefinitions[animal->type].field17_0x30;
        animal->minLap = AnimalDefinitions[animal->type].minLap;
        leaderIdx = NumAnimals;
        UpdateAnimalMtx(animal);
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        NumAnimals++;
        for (i = 0; i < NumOrcaFollowers; i++) {
            animal = &Animals[NumAnimals];
            animal->type = buoy->type;
            animal->floatMode = 0;
            animal->field27_0xa0 = leaderIdx;
            animal->scale = 0.6f;
            animal->position.x = Animals[leaderIdx].position.x;
            animal->position.y = Animals[leaderIdx].position.y;
            animal->position.z = Animals[leaderIdx].position.z;
            animal->yaw = buoy->initYAngle;
            animal->targetSpeed = Animals[leaderIdx].targetSpeed;
            animal->triggerRadius = Animals[leaderIdx].triggerRadius;
            animal->updateFunc = UpdateOrcaAnimal;
            animal->cullAndMatricesFunc = UpdateAnimalCullingAndMatrices_PointCull;
            UpdateAnimalMtx(animal);
            animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
            NumAnimals++;
        }
    }
}

void InitYellowHeliAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;

    if (buoy->count != 0) {
        animal = &Animals[NumAnimals];
        SoundStackPushAtPosition(6000.0f, 2000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                 &animal->velocity.z, 0x51, 0x40);
        animal->type = buoy->type;
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        animal->field27_0xa0 = 0xFF;
        animal->floatMode = 0;
        animal->position.x = buoy->initPosition.x;
        animal->position.y = buoy->initPosition.y;
        animal->position.z = buoy->initPosition.z;
        animal->yaw = buoy->initYAngle;
        animal->velocity.x = animal->velocity.y = animal->velocity.z = 0.0f;
        animal->animIdx = 0;
        animal->animFrame = 0;
        animal->state = buoy->animIdx;
        animal->stateTimer = 0;
        animal->targetSpeed = buoy->speed;
        animal->triggerRadius = buoy->triggerRadius;
        if (CourseVariantFiles[CourseId][WeatherIndex].weatherType == 4) {
            animal->reflectLODmode = 0;
        } else {
            animal->reflectLODmode = AnimalDefinitions[animal->type].unk33;
        }
        animal->updateFunc = UpdateYellowHeliAnimal;
        animal->cullAndMatricesFunc = UpdateYellowHeliCullingAndMatrices;
        animal->visibilityPerPlayer[0] = 0;
        animal->visibilityPerPlayer[1] = 0;
        animal->visibilityPerPlayer[2] = 0;
        animal->visibilityPerPlayer[3] = 0;
        UpdateAnimalMtx(animal);
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        NumAnimals++;
    }
}

void InitPenguinAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;
    s16 i;

    for (i = 0; i < buoy->count; i++) {
        animal = &Animals[NumAnimals];
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        animal->type = buoy->type;
        animal->field27_0xa0 = 0xFF;
        animal->scale = 1.5f;
        animal->floatMode = 0;
        animal->yaw = buoy->initYAngle;
        switch (buoy->animIdx) {
        case 0:
        case 2:
            animal->animIdx = 0;
            break;
        case 1:
            animal->animIdx = 1;
            break;
        case 3:
            animal->animIdx = 2;
            break;
        case 4:
            animal->animIdx = 3;
            break;
        default:
            animal->animIdx = 0;
            break;
        }
        animal->state = buoy->animIdx;
        animal->animFrame = 0;
        animal->targetSpeed = buoy->speed;
        animal->triggerRadius = buoy->triggerRadius;
        if (buoy->count == 1) {
            animal->position.x = buoy->initPosition.x;
            animal->position.y = animal->targetOffsetMaybe.y = buoy->initPosition.y;
            animal->position.z = buoy->initPosition.z;
        } else {
            animal->position.x = buoy->initPosition.x + (anotherRand() & 0x1FF) - 256.0f;
            animal->position.y = animal->targetOffsetMaybe.y = buoy->initPosition.y;
            animal->position.z = buoy->initPosition.z + (anotherRand() & 0xFF) - 128.0f;
        }
        animal->updateFunc = UpdatePenguinAnimal;
        animal->cullAndMatricesFunc = UpdatePenguinCullingAndMatrices;
        UpdateAnimalMtx(animal);
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        NumAnimals++;
    }
}

void InitBirdAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;
    s16 i;
    s16 leaderIdx = NumAnimals;
    s16 frameMask;

    for (i = 0; i < buoy->count; i++) {
        animal = &Animals[NumAnimals];
        if (i == 0) {
            animal->field27_0xa0 = 0xFF;
            switch (buoy->type) {
            case PIGEON:
                break;
            case DUCK:
                SoundStackPushAtPosition(3000.0f, 700.0f, &animal->position.x, &animal->position.z,
                                         &animal->velocity.x, &animal->velocity.z, 0x47, 0);
                break;
            case SEAGULL:
            default:
                SoundStackPushAtPosition(3000.0f, 700.0f, &animal->position.x, &animal->position.z,
                                         &animal->velocity.x, &animal->velocity.z, 0x4F, 0);
                break;
            }
        } else {
            animal->field27_0xa0 = leaderIdx;
        }
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        animal->type = buoy->type;
        animal->floatMode = buoy->animIdx;
        animal->state = buoy->animIdx;
        animal->targetSpeed = buoy->speed;
        // TODO: converted as unsigned, unlike the masks with a subtraction
        animal->animChangeStateMaybe = 200.0f + 10.0f * (anotherRand() & 0xFU);
        animal->updateFunc = UpdateBirdAnimal;
        animal->cullAndMatricesFunc = UpdateAnimalCullingAndAnimMatrices;
        switch (animal->floatMode) {
        case 1:
            animal->targetOffsetMaybe.x = (anotherRand() & 0x1FF) - 256;
            animal->targetOffsetMaybe.y = 0.0f;
            animal->targetOffsetMaybe.z = (anotherRand() & 0xFF) - 128;
            animal->position.x = buoy->initPosition.x + animal->targetOffsetMaybe.x;
            animal->position.z = buoy->initPosition.z + animal->targetOffsetMaybe.z;
            animal->position.y =
                20.0f + (CurrentWaterLevel + GetWaveHeightAt(animal->position.x, animal->position.z));
            animal->yaw = buoy->initYAngle;
            animal->animIdx = 0;
            animal->animFrame = 0;
            animal->triggerRadius = buoy->triggerRadius;
            break;
        case 0:
            animal->targetOffsetMaybe.x = (anotherRand() & 0x1FF) - 256;
            animal->targetOffsetMaybe.y = 0.0f;
            animal->targetOffsetMaybe.z = (anotherRand() & 0xFF) - 128;
            animal->position.x = buoy->initPosition.x + animal->targetOffsetMaybe.x;
            animal->position.y = buoy->initPosition.y;
            animal->position.z = buoy->initPosition.z + animal->targetOffsetMaybe.z;
            animal->yaw = buoy->initYAngle;
            animal->animIdx = 0;
            animal->animFrame = 0;
            animal->triggerRadius = buoy->triggerRadius;
            break;
        case 2:
        case 3:
            animal->floatMode = animal->state = 2;
            animal->targetOffsetMaybe.x = 0.0f;
            animal->targetOffsetMaybe.y = 20.0f + (anotherRand() & 0x7FU);
            animal->targetOffsetMaybe.z = 0.0f;
            animal->position.x = buoy->initPosition.x + 200.0f * SinTable[(i * 200 + 0x400) & 0xFFF];
            animal->position.y = buoy->initPosition.y;
            animal->position.z = buoy->initPosition.z + 300.0f * SinTable[(i * 300) & 0xFFF];
            animal->yaw = buoy->initYAngle;
            animal->animIdx = buoy->type == DUCK ? 0 : 1;
            animal->animIdx = buoy->type == PIGEON ? 0 : animal->animIdx;
            frameMask = animal->type == PIGEON ? 15 : 31;
            animal->animFrame = anotherRand() & frameMask;
            animal->triggerRadius = buoy->triggerRadius;
            animal->field30_0xa6 = anotherRand() & 40;
            break;
        }
        UpdateAnimalMtx(animal);
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        NumAnimals++;
    }
}

void InitFishAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;
    s16 i;

    for (i = 0; i < buoy->count; i++) {
        animal = &Animals[NumAnimals];
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        if (buoy->type == 11) {
            animal->type = i % 3 == 0 ? ORANGE_FISH : animal->type;
            animal->type = i % 3 == 1 ? YELLOW_FISH : animal->type;
            animal->type = i % 3 == 2 ? BLUE_YELLOW_FISH : animal->type;
        } else {
            animal->type = buoy->type;
        }
        animal->field27_0xa0 = 0xFF;
        animal->state = buoy->animIdx;
        animal->targetSpeed = buoy->speed;
        animal->scale = buoyIdx < 12 ? 1.0f : 0.8f;
        animal->updateFunc = UpdateFishAnimal;
        animal->cullAndMatricesFunc = UpdateFishCullingAndMatrices;
        switch (animal->state) {
        case 0:
        case 1:
            animal->animChangeStateMaybe = 200.0f + 10.0f * (anotherRand() & 0xFU);
            animal->floatMode = 5;
            animal->targetOffsetMaybe.x = (anotherRand() & 0x3FF) - 512;
            animal->targetOffsetMaybe.y = -(anotherRand() & 0x3F);
            animal->targetOffsetMaybe.z = (anotherRand() & 0x3FF) - 512;
            animal->position.x = buoy->initPosition.x + animal->targetOffsetMaybe.x;
            animal->position.y = buoy->initPosition.y + animal->targetOffsetMaybe.y;
            animal->position.z = buoy->initPosition.z + animal->targetOffsetMaybe.z;
            animal->animIdx = 0;
            animal->animFrame = 0;
            animal->triggerRadius = buoy->triggerRadius;
            animal->field30_0xa6 = anotherRand() & 20;
            break;
        }
        UpdateAnimalMtx(animal);
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        NumAnimals++;
    }
}

void RegisterAnimalOBBs(AnimalStruct* animal) {
    WorldOBB* dst;
    WorldOBB* src;
    s16 type;
    s16 i;

    if (animal->collisionType == 1) {
        type = animal->type;
        if (AnimalDefinitions[type].collisionType == 1) {
            animal->obbOutIdx = NumAnimalOBBs;
            animal->numOBBs = AnimalDefinitions[type].numPrisms;
            animal->obbList = AnimalDefinitions[type].collisionShapes.obbs;
        } else {
            animal->obbOutIdx = 0;
            animal->numOBBs = 0;
            animal->obbList = NULL;
            return;
        }
        for (i = 0; i < animal->numOBBs; i++) {
            if (NumAnimalOBBs >= MAX_ANIMAL_OBBS) {
                animal->numOBBs = 0;
                return;
            }
            dst = &AnimalOBBs[NumAnimalOBBs];
            src = &animal->obbList[i];
            PSMTXMultVec(animal->mtx, &src->corner, &dst->corner);
            MTXMultVecSR(animal->mtx, &src->axes[0], &dst->axes[0]);
            MTXMultVecSR(animal->mtx, &src->axes[1], &dst->axes[1]);
            MTXMultVecSR(animal->mtx, &src->axes[2], &dst->axes[2]);
            dst->extents[0] = src->extents[0];
            dst->extents[1] = src->extents[1];
            dst->extents[2] = src->extents[2];
            dst->isRamp = src->isRamp;
            dst->surfaceType = src->surfaceType;
            if (dst->isRamp != 0) {
                AnyAnimalOBBIsRamp = 1;
            }
            NumAnimalOBBs++;
        }
    }
}

// TODO: registers only: the original loads the type into r0 and AnimalDefinitions into r3 (RegisterAnimalOBBs,
// written the same way, matches with the type in r3). Ours keeps animal->type in an IR CSE temp, which is always
// coloured after the AnimalDefinitions load, so the original's type load must be a code generation temp made after
// that load, yet its type * 56 is still reused after the stores. Tried: no type local (reloads the type), s32/int/
// u32/enum/s8 type, type assigned in the index, before the outer if, at its declaration, the else branch first,
// a def pointer, decl orders, mwcc_whatif (also --greedy: no decision helps), rewrite_search (only u16, which
// changes the lha). Matches but invented: type read through one more copy (`t = animal->type; type = t;`, or a
// one-use inline `GetAnimalType(animal)` returning animal->type).
void RegisterAnimalPrisms(AnimalStruct* animal) {
    AnimalPrism* dst;
    AnimalPrism* src;
    s16 type;
    s16 i;

    if (animal->collisionType == 5) {
        type = animal->type;
        if (AnimalDefinitions[type].collisionType == 5) {
            animal->prismOutIdx = NumAnimalPrisms;
            animal->numPrisms = AnimalDefinitions[type].numPrisms;
            animal->prismList = AnimalDefinitions[type].collisionShapes.prisms;
        } else {
            animal->prismOutIdx = 0;
            animal->numPrisms = 0;
            animal->prismList = NULL;
            return;
        }
        for (i = 0; i < animal->numPrisms; i++) {
            if (NumAnimalPrisms >= MAX_ANIMAL_PRISMS) {
                OSReport("\nTOO MANY ANIMAL PRISMS (num = %d, max = %d)\n", animal->numPrisms, MAX_ANIMAL_PRISMS);
                animal->numPrisms = MAX_ANIMAL_PRISMS;
                return;
            }
            dst = &AnimalPrisms[NumAnimalPrisms];
            src = &animal->prismList[i];
            PSMTXMultVec(animal->mtx, &src->point, &dst->point);
            MTXMultVecSR(animal->mtx, &src->normal, &dst->normal);
            MTXMultVecSR(animal->mtx, &src->edge1, &dst->edge1);
            MTXMultVecSR(animal->mtx, &src->edge2, &dst->edge2);
            MTXMultVecSR(animal->mtx, &src->edge3, &dst->edge3);
            dst->edge3Dist = src->edge3Dist;
            dst->surface = src->surface;
            NumAnimalPrisms++;
        }
    }
}

void InitDefaultAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;
    s32 yawIdx;
    s16 i;

    for (i = 0; i < buoy->count; i++) {
        animal = &Animals[NumAnimals];
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        animal->type = buoy->type;
        animal->field27_0xa0 = 0xFF;
        animal->floatMode = 0;
        animal->animIdx = animal->state = buoy->animIdx;
        animal->animFrame = 0;
        animal->position.x = buoy->initPosition.x;
        animal->position.y = buoy->initPosition.y;
        animal->position.z = buoy->initPosition.z;
        animal->yaw = buoy->initYAngle;
        animal->targetSpeed = buoy->speed;
        animal->triggerRadius = buoy->triggerRadius;
        animal->minLap = AnimalDefinitions[animal->type].minLap;
        if (CourseVariantFiles[CourseId][WeatherIndex].weatherType == 4) {
            animal->reflectLODmode = 0;
        } else {
            animal->reflectLODmode = AnimalDefinitions[animal->type].unk33;
        }
        animal->updateFunc = UpdateDefaultAnimal;
        if (animal->type == 30 || animal->type == HARBOR_SHIP || animal->type == LAGOON_SAILBOAT ||
            animal->type == 63 || animal->type == ISLAND_RAMP || animal->type == HARBOR_RAMP) {
            animal->cullAndMatricesFunc = UpdateAnimalCullingAndMatrices_AABBCull;
        } else {
            animal->cullAndMatricesFunc = UpdateAnimalCullingAndMatrices_PointCull;
        }
        animal->visibilityPerPlayer[0] = 0;
        animal->visibilityPerPlayer[1] = 0;
        animal->visibilityPerPlayer[2] = 0;
        animal->visibilityPerPlayer[3] = 0;
        UpdateAnimalMtx(animal);
        animal->floatMode = AnimalDefinitions[animal->type].field3_0xe;
        animal->samplePoint1VelY = animal->samplePoint2VelY = animal->samplePoint3VelY = 0.0f;
        yawIdx = (4096 / 360.0f) * animal->yaw;
        animal->forwardMaybe.x = SinTable[(yawIdx + 0x400) & 0xFFF];
        animal->forwardMaybe.y = 0.0f;
        animal->forwardMaybe.z = SinTable[yawIdx & 0xFFF];
        animal->upMaybe.x = animal->upMaybe.z = 0.0f;
        animal->upMaybe.y = 1.0f;
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        animal->collisionType = AnimalDefinitions[animal->type].collisionType;
        animal->sphereRadius = AnimalDefinitions[animal->type].field10_0x1e;
        if (animal->collisionType == 1) {
            RegisterAnimalOBBs(animal);
        }
        NumAnimals++;
        if (animal->type == HARBOR_BOAT) {
            SoundStackPushAtPosition(6000.0f, 2000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0xA4, 0x40);
            SoundStackPushAtPosition(2000.0f, 2000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0xA7, 0x84800040);
        } else if (animal->type == BLUE_HELICOPTER) {
            SoundStackPushAtPosition(6000.0f, 2000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0x51, 0x40);
        } else if (animal->type == RED_HELICOPTER) {
            SoundStackPushAtPosition(6000.0f, 3000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0xCE, 0x40);
        }
    }
}

void InitObjectAnimal(s16 buoyIdx) {
    AnimalBuoy* buoy = &LoadedAnimalBuoys[buoyIdx];
    AnimalStruct* animal;
    s16 i;

    for (i = 0; i < buoy->count; i++) {
        animal = &Animals[NumAnimals];
        animal->curBuoyIdx = buoyIdx;
        animal->nextBuoyIdx = buoy->nextBuoyIdx;
        animal->type = buoy->type;
        animal->field27_0xa0 = 0xFF;
        animal->floatMode = AnimalDefinitions[animal->type].field3_0xe;
        animal->animIdx = animal->state = buoy->animIdx;
        animal->animFrame = 0;
        animal->position.x = buoy->initPosition.x;
        animal->position.y = buoy->initPosition.y;
        animal->position.z = buoy->initPosition.z;
        animal->yaw = buoy->initYAngle;
        animal->targetSpeed = buoy->speed;
        animal->triggerRadius = buoy->triggerRadius;
        animal->splashFrame = AnimalDefinitions[animal->type].field17_0x30;
        if (animal->type == HARBOR_FALLING_CRATE) {
            animal->minLap = animal->triggerRadius > 4500.0f ? 1 : AnimalDefinitions[animal->type].minLap;
        } else {
            animal->minLap = AnimalDefinitions[animal->type].minLap;
        }
        animal->updateFunc = UpdateObjectAnimal;
        animal->cullAndMatricesFunc = UpdateAnimalCullingAndMatrices_PointCull;
        animal->visibilityPerPlayer[0] = 0;
        animal->visibilityPerPlayer[1] = 0;
        animal->visibilityPerPlayer[2] = 0;
        animal->visibilityPerPlayer[3] = 0;
        UpdateAnimalMtx(animal);
        animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
        animal->collisionType = AnimalDefinitions[animal->type].collisionType;
        animal->sphereRadius = AnimalDefinitions[animal->type].field10_0x1e;
        NumAnimals++;
    }
}

void InitAndLoadAnimals(void) {
    s16 i;
    PAD_STACK(8);

    CountCourseAnimalBuoys();
    memset(AnimalFileContents, 0, sizeof(AnimalFileContents));
    if (!DVDOpen("Animal/Animals.all", &AnimalsAllFileInfos[0])) {
        OSPanic("wrAnimal.c", 2043, "Can't open file!!!");
    }
    for (i = 1; i < AnimalTypes; i++) {
        memcpy(&AnimalsAllFileInfos[i], &AnimalsAllFileInfos[0], sizeof(DVDFileInfo));
    }
    for (i = 0; i < AnimalTypes; i++) {
        if (AnimalTypeCounts[i] != 0) {
            CopyFileFragmentFromDVDToSRAM(&AnimalsAllEntryTable[i], &AnimalFileContents[i], &AnimalsAllFileInfos[i],
                                          LoadFileCallback);
        }
    }
}

// Fills AnimalsAllEntryTable from the offsets table at the start of Animal/Animals.all
void ParseAnimalsAllHeader(FileContents* file) {
    u32* header;
    s32 numEntries;
    s32 i;
    u32 start;
    u32 end;
    PAD_STACK(8);

    if (file->addr == NULL) {
        OSPanic("wrAnimal.c", 2135, "miP not allocated properly\n");
    }
    header = file->addr;
    numEntries = header[0];
    memset(AnimalsAllEntryTable, 0, sizeof(AnimalsAllEntryTable));
    for (i = 0; i < numEntries; i++) {
        start = header[i + 1];
        if (i == numEntries - 1) {
            end = AnimalsAllFileSize;
        } else {
            end = header[i + 2];
        }
        AnimalsAllEntryTable[i].length = OSRoundUp32B(end - start);
        AnimalsAllEntryTable[i].addr = (void*)start;
    }
}

// Animal files: a count, then offsets to the geometry, the texture palette and each animation
void InitAnimalsFromMemInfo(void) {
    AnimalDefinition* def;
    u32* header;
    s32 numEntries;
    s16 i;
    s32 j;
    u32 sceneOffset;
    u32 paletteOffset;
    u32 animOffset;
    s32 skipped = 0; // fabricated name; TODO: never read, maybe printed by stripped debug output
    PAD_STACK(0x10);

    if (KeepCourseDataLoadedMaybe != 1) {
        FreeAnimalAnimTables();
        for (i = 0; i < AnimalTypes; i++) {
            if (AnimalTypeCounts[i] != 0) {
                def = &AnimalDefinitions[i];
                header = AnimalFileContents[i].addr;
                numEntries = *header;
                if (numEntries < 2) {
                    skipped++;
                    continue;
                }
                sceneOffset = *++header;
                paletteOffset = *++header;
                AnimalQvStructArray[i].scenePtr = (Scene*)((u8*)AnimalFileContents[i].addr + sceneOffset);
                AnimalQvStructArray[i].sceneSizeBytes = paletteOffset - sceneOffset;
                AnimalQvStructArray[i].texPalette = (TEXPalettePtr)((u8*)AnimalFileContents[i].addr + paletteOffset);
                UnpackTexPalette(AnimalQvStructArray[i].texPalette);
                if (QvInitDynamicNODVDLOAD(&AnimalQvStructArray[i]) < 0) {
                    OSPanic("wrAnimal.c", 2249, "InitAnimalsFromMemInfo: error loading Animal Geometry\n");
                }
                VerifyQuickViewScene(&AnimalQvStructArray[i]);
                if (numEntries < 3) {
                    skipped++;
                    continue;
                }
                if (def->numAnims <= 0) {
                    skipped++;
                    continue;
                }
                if (def->numAnims != numEntries - 2) {
                    skipped++;
                    continue;
                }
                def->anims = OSAllocFromHeap(__OSCurrHeap, def->numAnims * sizeof(AnimData*));
                for (j = 0; j < def->numAnims; j++) {
                    animOffset = *++header;
                    LoadAnimalAnimation(def, j, (u8*)AnimalFileContents[i].addr + animOffset);
                }
            }
        }
    }
}

// TODO: registers only: the original keeps total in r0 and the buoy in r3 (ours r6 and r5).
// total is dead, maybe it was printed in the empty loop at the end.
// Puts each floating animal on the water: 101 = flat water, 1 = on the waves,
// 100 = on the waves and tilted by three points of its bounding box
void SnapAnimalsToWaterMaybe(void) {
    Vec edge1;
    Vec edge2;
    Vec normal;
    AnimalStruct* animal;
    BinObj* obj;
    s16 i;
    s32 yawIdx;
    PAD_STACK(8);

    for (i = 0; i < NumAnimals; i++) {
        animal = &Animals[i];
        if (animal->floatMode == 101) {
            animal->position.y = CurrentWaterLevel;
        } else if (animal->floatMode == 1) {
            animal->position.y = CurrentWaterLevel + GetWaveHeightAt(animal->position.x, animal->position.z);
        } else if (animal->floatMode == 100) {
            obj = AnimalQvStructArray[animal->type].scenePtr->objectPtrArray[0];
            animal->position.y = CurrentWaterLevel + GetWaveHeightAt(animal->position.x, animal->position.z);
            animal->samplePoint1.x = obj->aabb.minX;
            animal->samplePoint1.y = 0.0f;
            animal->samplePoint1.z = obj->aabb.minZ;
            animal->samplePoint2.x = obj->aabb.maxX;
            animal->samplePoint2.y = 0.0f;
            animal->samplePoint2.z = obj->aabb.minZ;
            animal->samplePoint3.x = 0.5f * (obj->aabb.minX + obj->aabb.maxX);
            animal->samplePoint3.y = 0.0f;
            animal->samplePoint3.z = obj->aabb.maxZ;
            PSMTXMultVec(animal->mtx, &animal->samplePoint1, &animal->samplePoint1);
            PSMTXMultVec(animal->mtx, &animal->samplePoint2, &animal->samplePoint2);
            PSMTXMultVec(animal->mtx, &animal->samplePoint3, &animal->samplePoint3);
            animal->samplePoint1.y = CurrentWaterLevel + GetWaveHeightAt(animal->samplePoint1.x, animal->samplePoint1.z);
            animal->samplePoint2.y = CurrentWaterLevel + GetWaveHeightAt(animal->samplePoint2.x, animal->samplePoint2.z);
            animal->samplePoint3.y = CurrentWaterLevel + GetWaveHeightAt(animal->samplePoint3.x, animal->samplePoint3.z);
            edge1.x = animal->samplePoint2.x - animal->samplePoint3.x;
            edge1.y = animal->samplePoint2.y - animal->samplePoint3.y;
            edge1.z = animal->samplePoint2.z - animal->samplePoint3.z;
            edge2.x = animal->samplePoint1.x - animal->samplePoint3.x;
            edge2.y = animal->samplePoint1.y - animal->samplePoint3.y;
            edge2.z = animal->samplePoint1.z - animal->samplePoint3.z;
            PSVECCrossProduct(&edge1, &edge2, &normal);
            PSVECNormalize(&normal, &normal);
            animal->upMaybe.x = normal.x;
            animal->upMaybe.y = normal.y;
            animal->upMaybe.z = normal.z;
            yawIdx = (4096 / 360.0f) * animal->yaw;
            animal->forwardMaybe.x = SinTable[(yawIdx + 0x400) & 0xFFF];
            animal->forwardMaybe.y = 0.0f;
            animal->forwardMaybe.z = SinTable[yawIdx & 0xFFF];
            UpdateAnimalLookAt(animal);
        }
    }
}

void CountCourseAnimalBuoys(void) {
    AnimalBuoy* buoy;
    s16 numTypes;
    AnimalDefinition* defs;
    s16 i;
    s32 total;

    if (NextGameState == REWARD_STATE) {
        LoadedAnimalBuoys = CourseAnimalBuoyLists[CourseId][21];
    } else {
        LoadedAnimalBuoys = CourseAnimalBuoyLists[CourseId][WeatherIndex];
    }
    NumLoadedAnimalBuoys = 0;
    memset(AnimalTypeCounts, 0, sizeof(AnimalTypeCounts));
    buoy = LoadedAnimalBuoys;
    numTypes = AnimalTypes;
    defs = AnimalDefinitions;
    total = 0;
    while (buoy->type != -1 && buoy->nextBuoyIdx != -1) {
        if (buoy->type < numTypes && buoy->type < MAX_ANIMAL_TYPES) {
            if (buoy->type == 11) {
                for (i = 0; i < buoy->count; i++) {
                    if (i % 3 == 0) {
                        AnimalTypeCounts[ORANGE_FISH]++;
                    } else if (i % 3 == 1) {
                        AnimalTypeCounts[YELLOW_FISH]++;
                    } else if (i % 3 == 2) {
                        AnimalTypeCounts[BLUE_YELLOW_FISH]++;
                    }
                }
            } else if (defs[buoy->type].numMtxs_0xa != 0) {
                AnimalTypeCounts[buoy->type] += buoy->count;
            }
            total += buoy->count;
        } else {
            AnimalTypeCounts[MAX_ANIMAL_TYPES]++;
        }
        NumLoadedAnimalBuoys++;
        buoy++;
    }
    if (GameKind_80690fe6 == 1) {
        AnimalTypeCounts[72]++;
    }
    if (GameKind_80690fe6 == 4) {
        AnimalTypeCounts[1]++;
    }
    for (i = 0; i < numTypes; i++) {
        defs[i]; // TODO: a dead read, maybe what is left of stripped debug output
    }
}

void AllocateAnimalMatrixMemory(void) {
    AnimalStruct* animal;
    s16 i;
    s16 j;

    for (i = 0; i < NumAnimals; i++) {
        animal = &Animals[i];
        if (animal->type != -1 && animal->type < AnimalTypes) {
            animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
            for (j = 0; j < NumHumanPlayers; j++) {
                if (animal->mtxs[j] != NULL) {
                    OSFreeToHeap(__OSCurrHeap, animal->mtxs[j]);
                }
                animal->mtxs[j] = NULL;
                animal->mtxs[j] = OSAllocFromHeap(__OSCurrHeap, animal->numParts * sizeof(Mtx));
                if (animal->mtxs[j] == NULL) {
                    OSPanic("wrAnimal.c", 2558, "AllocateAnimalMatrixMemory : Can't allocate memory for animal Mtx\n");
                }
                if (animal->reflectionMtxs[j] != NULL) {
                    OSFreeToHeap(__OSCurrHeap, animal->reflectionMtxs[j]);
                }
                animal->reflectionMtxs[j] = NULL;
                if (animal->reflectLODmode != 0) {
                    animal->reflectionMtxs[j] = OSAllocFromHeap(__OSCurrHeap, animal->numParts * sizeof(Mtx));
                    if (animal->reflectionMtxs[j] == NULL) {
                        OSPanic("wrAnimal.c", 2576,
                                "AllocateAnimalMatrixMemory : Can't allocate memory for animal Mtx\n");
                    }
                }
            }
        }
    }
}

// Turns the offsets of an animation in an animal file into pointers: an 8-byte header with the number of
// tracks at 0x4 and the number of frames at 0x6, then the AnimData, its track pointers, the tracks and the frames
void LoadAnimalAnimation(AnimalDefinition* def, s16 animIdx, u8* file) {
    u8* data = file + 8;
    u16 numTracks = *(u16*)(file + 4);
    u16 numFrames;
    s32 i;
    AnimData** anims = def->anims;
    s32 tracksOffset = numTracks * sizeof(AnimTrack*) + sizeof(AnimData);
    s32 framesOffset = tracksOffset + numTracks * sizeof(AnimTrack);
    AnimTrack* track;
    AnimData** slot;

    numFrames = *(u16*)(file + 6);
    for (i = 0; i < numTracks; i++) {
        track = (AnimTrack*)(data + tracksOffset + i * sizeof(AnimTrack));
        *(AnimTrack**)(data + sizeof(AnimData) + i * sizeof(AnimTrack*)) = track;
        track->numFrames = numFrames;
        track->frames = (AnimFrame*)(data + framesOffset);
        framesOffset += numFrames * sizeof(AnimFrame);
    }
    slot = &anims[animIdx];
    *slot = (AnimData*)data;
    (*slot)->numTracks = numTracks;
    (*slot)->tracks = (AnimTrack**)(data + sizeof(AnimData));
}

void VerifyQuickViewScene(QvStruct* qv) {
    if ((ScenePointer = qv->scenePtr) == NULL) {
        OSPanic("wrAnimal.c", 2638, "VerifyQuickViewScene(): Scene pointer is NULL!!!");
    }
    if ((ObjectPointer = (GeomStruct*)ScenePointer->objectPtrArray[0]) == NULL) {
        OSPanic("wrAnimal.c", 2643, "VerifyQuickViewScene(): Object pointer is null!!!");
    }
    if ((s32)ObjectPointer->numVerts <= 0) {
        OSPanic("wrAnimal.c", 2648, "VerifyQuickViewScene(): Vertex number is wrong!!");
    }
}

void FreeAnimals(void) {
    s32 i;
    s32 j;

    for (i = 0; i < MAX_ANIMALS; i++) {
        for (j = 0; j < NumHumanPlayers; j++) {
            if (Animals[i].type != -1 && Animals[i].mtxs[j] != NULL) {
                OSFreeToHeap(__OSCurrHeap, Animals[i].mtxs[j]);
                Animals[i].mtxs[j] = NULL;
            }
            if (Animals[i].type != -1 && Animals[i].reflectionMtxs[j] != NULL) {
                OSFreeToHeap(__OSCurrHeap, Animals[i].reflectionMtxs[j]);
                Animals[i].reflectionMtxs[j] = NULL;
            }
        }
    }
    FreeAnimalAnimTables();
    for (i = 0; i < AnimalTypes; i++) {
        if (AnimalFileContents[i].addr != NULL) {
            OSFreeToHeap(__OSCurrHeap, AnimalFileContents[i].addr);
            AnimalFileContents[i].addr = NULL;
        }
        if (AnimalQvStructArray[i].setupDLListP != NULL) {
            OSFreeToHeap(__OSCurrHeap, AnimalQvStructArray[i].setupDLListP);
            AnimalQvStructArray[i].setupDLListP = NULL;
        }
    }
    if (AnimalBuoyBufferMaybe != NULL) {
        OSFreeToHeap(__OSCurrHeap, AnimalBuoyBufferMaybe);
        AnimalBuoyBufferMaybe = NULL;
    }
    LoadedAnimalBuoys = NULL;
}

void FreeAnimalAnimTables(void) {
    s16 i;
    PAD_STACK(8);

    if (AnimalDefinitions != NULL) {
        for (i = 0; i < AnimalTypes; i++) {
            AnimalDefinition* def = &AnimalDefinitions[i];

            if (def->anims != NULL) {
                OSFreeToHeap(__OSCurrHeap, def->anims);
                def->anims = NULL;
            }
        }
    }
}

// Copies the position, direction and speed of the player that the animals react to
void UpdateAnimals(void) {
    AnimalStruct* animal;
    s16 i;
    s16 j;
    s16 type;
    f32 distSq;
    f32 minDistSq;
    AnimData** anims;
    s16 numFrames;
    JetSki* jetSki;
    f32 len;
    f32 speed;
    u8 texAnimDone[MAX_ANIMAL_TYPES];

    memset(texAnimDone, 0, sizeof(texAnimDone));
    AnimalFrameCounter++;
    if (GameKind_80690fe6 != 3) {
        AnimalRefPlayerIdx = 0;
        jetSki = &JetSkis[AnimalRefPlayerIdx];
        AnimalRefPlayerPosX = jetSki->position.x;
        AnimalRefPlayerPosY = jetSki->position.y;
        AnimalRefPlayerPosZ = jetSki->position.z;
        // TODO: maybe a bug: the length of the direction uses the distance from the start in z, not hullMoveDir.z
        len = sqrtf(jetSki->hullMoveDir.x * jetSki->hullMoveDir.x
            + (AnimalRefPlayerPosZ - AnimalRefPlayerInitPosZ) * (AnimalRefPlayerPosZ - AnimalRefPlayerInitPosZ));
        AnimalTargetX = len = len < 0.01f ? 0.01f : len;
        AnimalRefPlayerDirX = jetSki->hullMoveDir.x / len;
        AnimalRefPlayerDirY = jetSki->hullMoveDir.y;
        AnimalRefPlayerDirZ = jetSki->hullMoveDir.z / len;
        AnimalRefPlayerVelX = AnimalRefPlayerPosX - jetSki->prevFramePosition.x;
        AnimalRefPlayerVelY = AnimalRefPlayerPosY - jetSki->prevFramePosition.y;
        AnimalRefPlayerVelZ = AnimalRefPlayerPosZ - jetSki->prevFramePosition.z;
        AnimalRefPlayerSpeed = speed = sqrtf(AnimalRefPlayerVelX * AnimalRefPlayerVelX + AnimalRefPlayerVelZ * AnimalRefPlayerVelZ);
        speed = speed > AnimalRefPlayerMaxSpeed ? speed : AnimalRefPlayerMaxSpeed;
        AnimalRefPlayerMaxSpeed = speed > 70.0f ? 70.0f : speed;
    }
    for (i = 0; i < NumAnimals; i++) {
        animal = &Animals[i];
        type = animal->type;
        if (GameKind_80690fe6 == 3) {
            minDistSq = (JetSkis[0].position.x - animal->position.x) * (JetSkis[0].position.x - animal->position.x)
                + (JetSkis[0].position.z - animal->position.z) * (JetSkis[0].position.z - animal->position.z);
            AnimalRefPlayerIdx = 0;
            for (j = 1; j < NumHumanPlayers; j++) {
                distSq = (JetSkis[j].position.x - animal->position.x) * (JetSkis[j].position.x - animal->position.x)
                    + (JetSkis[j].position.z - animal->position.z) * (JetSkis[j].position.z - animal->position.z);
                if (distSq < minDistSq) {
                    minDistSq = distSq;
                    AnimalRefPlayerIdx = j;
                }
            }
            jetSki = &JetSkis[AnimalRefPlayerIdx];
            AnimalRefPlayerPosX = jetSki->position.x;
            AnimalRefPlayerPosY = jetSki->position.y;
            AnimalRefPlayerPosZ = jetSki->position.z;
            // TODO: maybe a bug: the length of the direction uses the distance from the start in z, not hullMoveDir.z
            len = sqrtf(jetSki->hullMoveDir.x * jetSki->hullMoveDir.x
                + (AnimalRefPlayerPosZ - AnimalRefPlayerInitPosZ) * (AnimalRefPlayerPosZ - AnimalRefPlayerInitPosZ));
            AnimalTargetX = len = len < 0.01f ? 0.01f : len;
            AnimalRefPlayerDirX = jetSki->hullMoveDir.x / len;
            AnimalRefPlayerDirY = jetSki->hullMoveDir.y;
            AnimalRefPlayerDirZ = jetSki->hullMoveDir.z / len;
            AnimalRefPlayerVelX = AnimalRefPlayerPosX - jetSki->prevFramePosition.x;
            AnimalRefPlayerVelY = AnimalRefPlayerPosY - jetSki->prevFramePosition.y;
            AnimalRefPlayerVelZ = AnimalRefPlayerPosZ - jetSki->prevFramePosition.z;
            AnimalRefPlayerSpeed = speed = sqrtf(AnimalRefPlayerVelX * AnimalRefPlayerVelX + AnimalRefPlayerVelZ * AnimalRefPlayerVelZ);
            speed = speed > AnimalRefPlayerMaxSpeed ? speed : AnimalRefPlayerMaxSpeed;
            AnimalRefPlayerMaxSpeed = speed > 70.0f ? 70.0f : speed;
        }
        if (type != -1 && type < AnimalTypes) {
            anims = AnimalDefinitions[type].anims;
            if (anims != NULL) {
                numFrames = anims[animal->animIdx]->tracks[0]->numFrames;
                animal->animFrame = (animal->animFrame + 1) % numFrames;
            }
            AnimalWaterHeight = CurrentWaterLevel + GetWaveHeightAt(animal->position.x, animal->position.z);
            if (!texAnimDone[type]) {
                AdvanceQvTexAnim(&AnimalQvStructArray[type], 16);
                texAnimDone[type] = TRUE;
            }
            animal->updateFunc(i);
            if (animal->floatMode == 100) {
                UpdateAnimalLookAt(animal);
            } else {
                UpdateAnimalMtx(animal);
            }
            animal->numParts = AnimalDefinitions[animal->type].numMtxs_0xa;
            if (animal->collisionType == 1) {
                UpdateAnimalOBBs(animal);
            } else if (animal->collisionType == 5) {
                UpdateAnimalPrisms(animal);
            }
        }
    }
}

void PrepareAnimalsForRender(void) {
    AnimalStruct* animal;
    s16 i;

    for (i = 0; i < NumAnimals; i++) {
        animal = &Animals[i];
        if (animal->type != -1 && animal->type < AnimalTypes) {
            animal->cullAndMatricesFunc(i);
        }
    }
}

void DrawAnimals(void) {
    AnimalStruct* animal;
    s16 i;

    GXSetChanMatColor(GX_COLOR0A0, WhiteColor);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    for (i = 0; i < NumAnimals; i++) {
        animal = &Animals[i];
        if (animal->visibilityPerPlayer[PlayerWindowToRender] != -1) {
            if (animal->type != -1 && animal->type < AnimalTypes) {
                DrawAnimal(i);
            }
        }
    }
}

void DrawAnimalReflections(void) {
    AnimalStruct* animal;
    s16 i;

    GXSetChanMatColor(GX_COLOR0A0, WhiteColor);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    for (i = 0; i < NumAnimals; i++) {
        animal = &Animals[i];
        if (animal->reflectLODmode != 0 && animal->visibilityPerPlayer[PlayerWindowToRender] != -1) {
            if (animal->type != -1 && animal->type < AnimalTypes) {
                DrawAnimalReflection(i);
            }
        }
    }
}

void DrawAnimalPart(GeomStruct* part) {
    s16 i;
    s32 mat;

    GXCallDisplayList(part->setup.setupDL, part->setup.setupDLSize & 0xFFFF);
    for (i = 0; i < part->numSubMeshes; i++) {
        if (part->subMeshes[i].dlSize32 == -1) {
            GXCallDisplayList(part->subMeshes[i].dl->setupDL, part->subMeshes[i].dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(part->subMeshes[i].dl->data, part->subMeshes[i].dl->size);
        } else {
            mat = part->subMeshes[i].materialIdx;
            SetMaterialTevStages(-2, 0);
            SetMaterialRenderState(-2);
            SetMaterialTextures(-2, 0);
            SetMaterialTextures(mat, part->texAnimTimer);
            SetMaterialTevStages(mat, part->texAnimTimer);
            SetMaterialRenderState(mat);
            SetupSubMeshVtxDesc(part, i);
            GXCallDisplayList(part->subMeshes[i].dl, part->subMeshes[i].dlSize32 << 5);
        }
    }
}

void DrawAnimal(s16 idx) {
    AnimalStruct* animal = &Animals[idx];
    s16 numBatches;
    s16 numParts = animal->numParts;
    Mtx* mtxs = animal->mtxs[PlayerWindowToRender];
    s16 i;
    s16 remainder;
    s16 count;
    s16 quot;
    s16 j;
    s16 start;

    CurQvStruct = &AnimalQvStructArray[animal->type];
    ScenePointer = CurQvStruct->scenePtr;
    CurTexPalette = CurQvStruct->texPalette;
    CurScenePtr = CurQvStruct->scenePtr;
    if (numParts > 10) {
        quot = numParts / 10;
        remainder = numParts % 10;
        numBatches = remainder != 0 ? quot + 1 : quot;
        count = 10;
        for (i = 0; i < numBatches; i++) {
            if (i == numBatches - 1) {
                count = remainder;
            }
            start = i * 10;
            for (j = 0; j < count; j++) {
                GXLoadPosMtxImm(mtxs[start + j], GXPosMtxIds[j]);
            }
            for (j = 0; j < count; j++) {
                ObjectPointer = (GeomStruct*)ScenePointer->objectPtrArray[start + j];
                DrawAnimalPart(ObjectPointer);
            }
        }
    } else {
        for (i = 0; i < numParts; i++) {
            GXLoadPosMtxImm(mtxs[i], GXPosMtxIds[i]);
        }
        for (i = 0; i < numParts; i++) {
            ObjectPointer = (GeomStruct*)ScenePointer->objectPtrArray[i];
            DrawAnimalPart(ObjectPointer);
        }
    }
}

void DrawAnimalReflection(s16 idx) {
    AnimalStruct* animal = &Animals[idx];
    s16 type = animal->type;
    s16 numParts = animal->numParts;
    Mtx* mtxs = animal->reflectionMtxs[PlayerWindowToRender];
    AnimalDefinition* def;
    s16 i;
    s16 first;
    s16 end;

    CurQvStruct = &AnimalQvStructArray[type];
    ScenePointer = CurQvStruct->scenePtr;
    CurTexPalette = CurQvStruct->texPalette;
    CurScenePtr = CurQvStruct->scenePtr;
    if (animal->reflectLODmode == 2) {
        // the low-detail reflection objects follow the normal ones
        def = &AnimalDefinitions[type];
        if (ScenePointer->numObjects != def->numMtxs_0xa * 2) {
            OSReport("%s flagged for LOD reflection but wrong # of objects (%d vs %d)\n", def->name,
                     ScenePointer->numObjects, def->numMtxs_0xa * 2);
            return;
        }
        first = def->numMtxs_0xa;
        end = first + numParts;
    } else {
        first = 0;
        end = numParts;
    }
    for (i = 0; i < numParts; i++) {
        GXLoadPosMtxImm(mtxs[i], GXPosMtxIds[i]);
    }
    for (i = first; i < end; i++) {
        ObjectPointer = (GeomStruct*)ScenePointer->objectPtrArray[i];
        DrawAnimalPart(ObjectPointer);
    }
}

// Moves the tutorial dolphin back to where it was when a point up to 500 units ahead is in a wall,
// the terrain, an OBB or one of the blocked circles
void TutDolphinUndoMoveIfBlockedAhead(AnimalStruct* animal, f32 oldX, f32 oldY, f32 oldZ) {
    f32 nx;
    f32 ny;
    f32 nz;
    f32 x;
    f32 y;
    f32 z;
    f32 aheadX;
    f32 aheadZ;
    CircleXZ* circle;
    s16 i;
    s16 j;

    y = animal->position.y - 10.0f;
    aheadX = 500.0f * animal->forwardMaybe.x;
    aheadZ = 500.0f * animal->forwardMaybe.z;
    for (i = 0; i < 8; i++) {
        x = animal->position.x + aheadX / 8 * i;
        z = animal->position.z + aheadZ / 8 * i;
        if (GetPointPenetrationInTerrain(x, y, z, &nx, &ny, &nz) + GetPointPenetrationInWorldOBBs(x, y, z, &nx, &ny, &nz)
                + GetPointPenetrationInWalls(x, z, &nx, &nz) > 0.0) {
            animal->position.x = oldX;
            animal->position.y = oldY;
            animal->position.z = oldZ;
            animal->velocity.x = 0.0f;
            animal->velocity.y = 0.0f;
            animal->velocity.z = 0.0f;
            return;
        }
        circle = TutDolphinBlockedCircles;
        for (j = 0; j < 26; j++) {
            if ((x - circle->x) * (x - circle->x) + (z - circle->z) * (z - circle->z) <= circle->radiusSq) {
                animal->position.x = oldX;
                animal->position.y = oldY;
                animal->position.z = oldZ;
                animal->velocity.x = 0.0f;
                animal->velocity.y = 0.0f;
                animal->velocity.z = 0.0f;
                return;
            }
            circle++;
        }
    }
}

// The tutorial dolphins: the followers swim in formation behind the leader, which follows its buoys while the
// player keeps up (floatMode 0) and otherwise waits ahead of the player (floatMode 5)
void UpdateTutDolphinAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    Camera* camera = Cameras;
    f32 oldX = animal->position.x;
    f32 oldY = animal->position.y;
    f32 oldZ = animal->position.z;
    AnimFrame* frame = &AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->frames[animal->animFrame];
    f32 angle;
    s32 angleIdx;
    s32 r;
    s32 i;
    s32 best;
    PAD_STACK(8);

    animal->velocity.y = oldY + (1.0f / 16) * frame->pos[1] - animal->field21_0x84;
    animal->field20_0x80 = animal->position.x;
    animal->field21_0x84 = animal->position.y + (1.0f / 16) * frame->pos[1];
    animal->field22_0x88 = animal->position.z;
    angleIdx = (4096 / 360.0f) * animal->yaw;
    animal->forwardMaybe.x = SinTable[(angleIdx + 0x400) & 0xFFF];
    animal->forwardMaybe.z = SinTable[angleIdx & 0xFFF];

    if (animal->field27_0xa0 != 0xFF) {
        AnimalTargetY = Animals[animal->field27_0xa0].yaw - 180.0f;
        switch (idx - animal->field27_0xa0) {
        case 1:
            angleIdx = (4096 / 360.0f) * (AnimalTargetY - 30.0f);
            AnimalTargetX = Animals[animal->field27_0xa0].position.x + 150.0f * SinTable[(angleIdx + 0x400) & 0xFFF];
            AnimalTargetZ = Animals[animal->field27_0xa0].position.z + 150.0f * SinTable[angleIdx & 0xFFF];
            break;
        case 2:
            angleIdx = (4096 / 360.0f) * (30.0f + AnimalTargetY);
            AnimalTargetX = Animals[animal->field27_0xa0].position.x + 200.0f * SinTable[(angleIdx + 0x400) & 0xFFF];
            AnimalTargetZ = Animals[animal->field27_0xa0].position.z + 200.0f * SinTable[angleIdx & 0xFFF];
            break;
        case 3:
            angleIdx = (4096 / 360.0f) * AnimalTargetY;
            AnimalTargetX = Animals[animal->field27_0xa0].position.x + 220.0f * SinTable[(angleIdx + 0x400) & 0xFFF];
            AnimalTargetZ = Animals[animal->field27_0xa0].position.z + 220.0f * SinTable[angleIdx & 0xFFF];
            break;
        }
        animal->targetSpeed = sqrtf((AnimalTargetX - animal->position.x) * (AnimalTargetX - animal->position.x) +
                                    (AnimalTargetZ - animal->position.z) * (AnimalTargetZ - animal->position.z)) /
                              10.0f;
        animal->targetSpeed = animal->targetSpeed > 80.0f ? 80.0f : animal->targetSpeed;
        AnimalHeadingDelta = Normalize_Minus180_180(Vec2ToAngleDeg(AnimalTargetX - animal->position.x, -(AnimalTargetZ - animal->position.z)) - animal->yaw);
        if (AnimalHeadingDelta >= 2.0f) {
            animal->yaw = Normalize0_360(2.0f + animal->yaw);
            if (AnimalHeadingDelta > 45.0f) {
                animal->yaw = Normalize0_360(5.0f + animal->yaw);
            }
        }
        if (AnimalHeadingDelta <= -2.0f) {
            animal->yaw = Normalize0_360(animal->yaw - 2.0f);
            if (AnimalHeadingDelta < -45.0f) {
                animal->yaw = Normalize0_360(animal->yaw - 5.0f);
            }
        }
        if (ABS(AnimalHeadingDelta) < 2.0f) {
            animal->yaw = Normalize0_360(Vec2ToAngleDeg(AnimalTargetX - animal->position.x, -(AnimalTargetZ - animal->position.z)));
        }
        animal->roll = Normalize_Minus180_180(animal->roll + 0.1f * Normalize_Minus180_180(AnimalHeadingDelta / 3.0f - animal->roll));
        animal->roll = animal->roll > 45.0f ? 45.0f : animal->roll;
        animal->roll = animal->roll < -45.0f ? -45.0f : animal->roll;
        animal->roll = Normalize0_360(animal->roll);
        AnimalCurSpeed = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
        AnimalMoveSpeed = AnimalCurSpeed + 0.15f * (animal->targetSpeed * ((180.0f - ABS(AnimalHeadingDelta)) / 180.0f) - AnimalCurSpeed);
        angleIdx = (4096 / 360.0f) * animal->yaw;
        // TODO: nested assignment (a fakematch); as separate statements, velocity is reloaded from memory
        // and UpdateTutDolphinAnimal, UpdateFishAnimal and UpdateOrcaAnimal stop matching
        animal->position.x += animal->velocity.x = AnimalMoveSpeed * SinTable[(angleIdx + 0x400) & 0xFFF];
        animal->position.z += animal->velocity.z = AnimalMoveSpeed * SinTable[angleIdx & 0xFFF];
        UpdateDolphinBehavior(idx);
        return;
    }

    if (animal->floatMode == 0) {
        AnimalTargetX = LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x;
        AnimalTargetY = LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.y - 20.0f +
                       (CurrentWaterLevel + GetWaveHeightAt(animal->field20_0x80, animal->field22_0x88));
        AnimalTargetZ = LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z;
        AnimalHeadingDelta = Normalize_Minus180_180(Vec2ToAngleDeg(AnimalTargetX - animal->position.x, -(AnimalTargetZ - animal->position.z)) - animal->yaw);
        if (AnimalHeadingDelta >= 2.0f) {
            animal->yaw = Normalize0_360(2.0f + animal->yaw);
            if (AnimalHeadingDelta > 45.0f) {
                animal->yaw = Normalize0_360(5.0f + animal->yaw);
            }
        }
        if (AnimalHeadingDelta <= -2.0f) {
            animal->yaw = Normalize0_360(animal->yaw - 2.0f);
            if (AnimalHeadingDelta < -45.0f) {
                animal->yaw = Normalize0_360(animal->yaw - 5.0f);
            }
        }
        if (ABS(AnimalHeadingDelta) < 2.0f) {
            animal->yaw = Normalize0_360(Vec2ToAngleDeg(AnimalTargetX - animal->position.x, -(AnimalTargetZ - animal->position.z)));
        }
        animal->roll = Normalize_Minus180_180(animal->roll + 0.1 * Normalize_Minus180_180(AnimalHeadingDelta / 3.0f - animal->roll));
        if (animal->roll > 45.0f) {
            animal->roll = 45.0f;
        }
        if (animal->roll < -45.0f) {
            animal->roll = -45.0f;
        }
        animal->roll = Normalize0_360(animal->roll);
        animal->position.y += 0.03f * (AnimalTargetY - animal->position.y);
        TutDolphinSpeedScale = 0.2f;
        TutDolphinDist = sqrtf((animal->position.x - AnimalRefPlayerPosX) * (animal->position.x - AnimalRefPlayerPosX) +
                             (animal->position.z - AnimalRefPlayerPosZ) * (animal->position.z - AnimalRefPlayerPosZ));
        if (TutDolphinDist < 1000.0f) {
            TutDolphinSpeedScale = 0.2f + 1.5f * ((1000.0f - TutDolphinDist + 200.0f * SinTable[(AnimalFrameCounter * 2) & 0xFFF]) / 1000.0f);
        }
        TutDolphinSpeedScale = LoadedAnimalBuoys[animal->curBuoyIdx - 1].animIdx == 2 ? 1.0f : TutDolphinSpeedScale;
        TutDolphinSpeedScale = TutDolphinSpeedScale > 1.2f ? 1.2f : TutDolphinSpeedScale;
        AnimalCurSpeed = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
        AnimalMoveSpeed = AnimalCurSpeed + 0.15f * (TutDolphinSpeedScale * (AnimalRefPlayerMaxSpeed * ((180.0f - ABS(AnimalHeadingDelta)) / 180.0f)) - AnimalCurSpeed);
        if (animal->field21_0x84 < AnimalWaterHeight) {
            angleIdx = (4096 / 360.0f) * animal->yaw;
            // TODO: nested assignment (a fakematch); as separate statements, velocity is reloaded from memory
            // and UpdateTutDolphinAnimal, UpdateFishAnimal and UpdateOrcaAnimal stop matching
            animal->position.x += animal->velocity.x = AnimalMoveSpeed * SinTable[(angleIdx + 0x400) & 0xFFF];
            animal->position.z += animal->velocity.z = AnimalMoveSpeed * SinTable[angleIdx & 0xFFF];
        } else {
            animal->position.x += animal->velocity.x;
            animal->position.z += animal->velocity.z;
        }
        if ((animal->position.x - AnimalTargetX) * (animal->position.x - AnimalTargetX) +
                (animal->position.z - AnimalTargetZ) * (animal->position.z - AnimalTargetZ) < 400.0f * 400.0f) {
            animal->curBuoyIdx = animal->nextBuoyIdx;
            animal->nextBuoyIdx = LoadedAnimalBuoys[animal->curBuoyIdx].nextBuoyIdx;
            animal->triggerRadius = LoadedAnimalBuoys[animal->curBuoyIdx].triggerRadius;
            if (animal->stateTimer > 100) {
                animal->state = 0;
                animal->stateTimer = 0;
            }
            if (animal->curBuoyIdx == 3) {
                if (animal->field30_0xa6 == 1) {
                    animal->state = 3;
                    animal->stateTimer = 0;
                    TutDolphinLaps++;
                    switch (TutDolphinLaps) {
                    case 3:
                        Animals[idx + 1].type = TUT_DOLPHIN;
                        NumTutDolphinFollowers = NumTutDolphinFollowers < 1 ? 1 : NumTutDolphinFollowers;
                        break;
                    case 5:
                        Animals[idx + 2].type = TUT_DOLPHIN;
                        NumTutDolphinFollowers = NumTutDolphinFollowers < 2 ? 2 : NumTutDolphinFollowers;
                        break;
                    case 7:
                        Animals[idx + 3].type = TUT_DOLPHIN;
                        NumTutDolphinFollowers = NumTutDolphinFollowers < 3 ? 3 : NumTutDolphinFollowers;
                        break;
                    }
                }
                animal->field30_0xa6 = 1;
            }
            if (LoadedAnimalBuoys[animal->curBuoyIdx - 1].animIdx == 2) {
                r = anotherRand() % 9U;
                if (r >= 0 && r < 4) {
                    animal->state = 3;
                }
                if (r >= 4 && r < 9) {
                    animal->state = 4;
                }
                animal->stateTimer = 0;
            }
        }
        UpdateDolphinBehavior(idx);
        angle = Vec2ToAngleDeg(animal->position.x - AnimalRefPlayerPosX, -(animal->position.z - AnimalRefPlayerPosZ));
        AnimalTargetZ = Normalize_Minus180_180(-Vec2ToAngleDeg(AnimalRefPlayerDirX, AnimalRefPlayerDirZ) - angle);
        if (ABS(AnimalTargetZ) > 120.0f || AnimalRefPlayerSpeed < 10.0f ||
            (animal->position.x - AnimalRefPlayerPosX) * (animal->position.x - AnimalRefPlayerPosX) +
                    (animal->position.z - AnimalRefPlayerPosZ) * (animal->position.z - AnimalRefPlayerPosZ) > 2000.0f * 2000.0f) {
            animal->floatMode = 5;
            animal->state = 0;
            best = -1;
            AnimalTargetX = 2000000000.0f;
            for (i = 0; i < NumTutDolphinAnimals - 1; i++) {
                AnimalTargetY = (AnimalRefPlayerPosX - LoadedAnimalBuoys[i].initPosition.x) * (AnimalRefPlayerPosX - LoadedAnimalBuoys[i].initPosition.x) +
                               (AnimalRefPlayerPosZ - LoadedAnimalBuoys[i].initPosition.z) * (AnimalRefPlayerPosZ - LoadedAnimalBuoys[i].initPosition.z);
                if (AnimalTargetY < AnimalTargetX) {
                    best = i;
                    AnimalTargetX = AnimalTargetY;
                }
            }
            animal->curBuoyIdx = best;
        }
        AnimalTargetX = camera->camPos.x - animal->position.x;
        AnimalTargetY = camera->camPos.z - animal->position.z;
        AnimalTargetZ = Normalize0_360(-Vec2ToAngleDeg(camera->field13_0x70, camera->field14_0x74));
        AnimalHeadingDelta = Normalize0_360(Vec2ToAngleDeg(animal->position.x - camera->camPos.x, -(animal->position.z - camera->camPos.z)));
        if (AnimalTargetX * AnimalTargetX + AnimalTargetY * AnimalTargetY > 4000.0f * 4000.0f ||
            (ABS(Normalize_Minus180_180(AnimalHeadingDelta - AnimalTargetZ)) > 100.0f &&
             AnimalTargetX * AnimalTargetX + AnimalTargetY * AnimalTargetY > 500.0f * 500.0f)) {
            AnimalTargetX = animal->position.x;
            AnimalTargetY = animal->position.z;
            AnimalMoveSpeed = Normalize0_360(180.0f - Vec2ToAngleDeg(camera->field13_0x70, camera->field14_0x74));
            angleIdx = (4096 / 360.0f) * AnimalMoveSpeed;
            animal->position.x = camera->camPos.x + 200.0f * SinTable[(angleIdx + 0x400) & 0xFFF];
            animal->position.z = camera->camPos.z + 200.0f * SinTable[angleIdx & 0xFFF];
        }
    } else if (animal->floatMode == 5) {
        animal->field30_0xa6 = 0;
        TutDolphinLaps = 0;
        AnimalMoveSpeed = Normalize0_360(-Vec2ToAngleDeg(camera->field13_0x70, camera->field14_0x74));
        angleIdx = (4096 / 360.0f) * AnimalMoveSpeed;
        AnimalTargetX = AnimalRefPlayerPosX + 600.0f * SinTable[(angleIdx + 0x400) & 0xFFF];
        AnimalTargetY = AnimalRefPlayerPosZ + 600.0f * SinTable[angleIdx & 0xFFF];
        AnimalTargetZ = LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x;
        AnimalHeadingDelta = LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z;
        AnimalCurSpeed = sqrtf((AnimalTargetX - AnimalTargetZ) * (AnimalTargetX - AnimalTargetZ) +
                             (AnimalTargetY - AnimalHeadingDelta) * (AnimalTargetY - AnimalHeadingDelta));
        if (AnimalCurSpeed > 500.0f) {
            AnimalCurSpeed = 500.0f;
        }
        AnimalHeadingDelta = Normalize0_360(Vec2ToAngleDeg(AnimalTargetZ - AnimalTargetX, -(AnimalHeadingDelta - AnimalTargetY)));
        if (Normalize_Minus180_180(AnimalHeadingDelta - AnimalMoveSpeed) > 90.0f) {
            AnimalHeadingDelta = Normalize0_360(90.0f + AnimalMoveSpeed);
        }
        if (Normalize_Minus180_180(AnimalHeadingDelta - AnimalMoveSpeed) < -90.0f) {
            AnimalHeadingDelta = Normalize0_360(AnimalMoveSpeed - 90.0f);
        }
        angleIdx = (4096 / 360.0f) * AnimalHeadingDelta;
        AnimalTargetX += AnimalCurSpeed * SinTable[(angleIdx + 0x400) & 0xFFF];
        AnimalTargetZ = AnimalTargetY + AnimalCurSpeed * SinTable[angleIdx & 0xFFF];
        AnimalTargetY = (CurrentWaterLevel + GetWaveHeightAt(AnimalTargetX, AnimalTargetZ)) - 20.0f;
        AnimalHeadingDelta = Normalize_Minus180_180(Vec2ToAngleDeg(AnimalTargetX - animal->position.x, -(AnimalTargetZ - animal->position.z)) - animal->yaw);
        if (animal->animIdx != 0) {
            if (AnimalHeadingDelta >= 2.0f) {
                animal->yaw = Normalize0_360(2.0f + animal->yaw);
                if (AnimalHeadingDelta > 45.0f) {
                    animal->yaw = Normalize0_360(5.0f + animal->yaw);
                }
            }
            if (AnimalHeadingDelta <= -2.0f) {
                animal->yaw = Normalize0_360(animal->yaw - 2.0f);
                if (AnimalHeadingDelta < -45.0f) {
                    animal->yaw = Normalize0_360(animal->yaw - 5.0f);
                }
            }
            if (ABS(AnimalHeadingDelta) < 2.0f) {
                animal->yaw = Normalize0_360(Vec2ToAngleDeg(AnimalTargetX - animal->position.x, -(AnimalTargetZ - animal->position.z)));
            }
        }
        animal->position.y += 0.03 * (AnimalTargetY - animal->position.y);
        TutDolphinSpeedScale = AnimalRefPlayerSpeed / AnimalRefPlayerMaxSpeed;
        TutDolphinDist = sqrtf((animal->position.x - AnimalTargetX) * (animal->position.x - AnimalTargetX) +
                             (animal->position.z - AnimalTargetZ) * (animal->position.z - AnimalTargetZ));
        if (TutDolphinDist < 2000.0f) {
            TutDolphinSpeedScale = 1.2 * (TutDolphinDist / 2000.0f) + TutDolphinSpeedScale;
        }
        if ((animal->position.x - AnimalTargetX) * (animal->position.x - AnimalTargetX) +
                (animal->position.z - AnimalTargetZ) * (animal->position.z - AnimalTargetZ) < 50.0f * 50.0f) {
            TutDolphinSpeedScale = 0.0f;
            if (animal->animIdx != 0) {
                animal->state = 1;
            }
            animal->yaw = Normalize0_360(animal->yaw + 0.1 * Normalize_Minus180_180(Vec2ToAngleDeg(animal->position.x - AnimalRefPlayerPosX, -(animal->position.z - AnimalRefPlayerPosZ)) - animal->yaw));
        } else {
            animal->state = 0;
        }
        if (animal->animIdx != 0) {
            animal->roll = Normalize_Minus180_180(animal->roll + 0.1 * Normalize_Minus180_180(AnimalHeadingDelta / 3.0f - animal->roll));
            animal->roll = animal->roll > 45.0f ? 45.0f : animal->roll;
            animal->roll = animal->roll < -45.0f ? -45.0f : animal->roll;
        } else {
            animal->roll = 0.0f;
            animal->pitch = 0.0f;
        }
        TutDolphinSpeedScale = TutDolphinSpeedScale > 1.5 ? 1.5 : TutDolphinSpeedScale;
        AnimalCurSpeed = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
        AnimalMoveSpeed = AnimalCurSpeed + 0.15 * (TutDolphinSpeedScale * (AnimalRefPlayerMaxSpeed * ((180.0f - ABS(AnimalHeadingDelta)) / 180.0f)) - AnimalCurSpeed);
        AnimalTargetX = animal->position.x;
        AnimalTargetY = animal->position.y;
        AnimalTargetZ = animal->position.z;
        if (animal->field21_0x84 < AnimalWaterHeight) {
            angleIdx = (4096 / 360.0f) * animal->yaw;
            // TODO: nested assignment (a fakematch); as separate statements, velocity is reloaded from memory
            // and UpdateTutDolphinAnimal, UpdateFishAnimal and UpdateOrcaAnimal stop matching
            animal->position.x += animal->velocity.x = AnimalMoveSpeed * SinTable[(angleIdx + 0x400) & 0xFFF];
            animal->position.z += animal->velocity.z = AnimalMoveSpeed * SinTable[angleIdx & 0xFFF];
        } else {
            animal->position.x += animal->velocity.x;
            animal->position.z += animal->velocity.z;
        }
        UpdateDolphinBehavior(idx);
        AnimalTargetX = sqrtf((animal->position.x - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) * (animal->position.x - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) +
                             (animal->position.z - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z) * (animal->position.z - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z));
        if (AnimalTargetX < 1000.0f && AnimalRefPlayerSpeed > 11.0f) {
            animal->floatMode = 0;
            animal->curBuoyIdx = animal->nextBuoyIdx;
            animal->curBuoyIdx = LoadedAnimalBuoys[animal->curBuoyIdx].nextBuoyIdx;
            animal->state = 0;
        }
        if (AnimalTargetX > 3000.0f) {
            best = -1;
            AnimalTargetX = 2000000000.0f;
            for (i = 0; i < NumTutDolphinAnimals - 1; i++) {
                AnimalTargetY = (AnimalRefPlayerPosX - LoadedAnimalBuoys[i].initPosition.x) * (AnimalRefPlayerPosX - LoadedAnimalBuoys[i].initPosition.x) +
                               (AnimalRefPlayerPosZ - LoadedAnimalBuoys[i].initPosition.z) * (AnimalRefPlayerPosZ - LoadedAnimalBuoys[i].initPosition.z);
                if (AnimalTargetY < AnimalTargetX) {
                    best = i;
                    AnimalTargetX = AnimalTargetY;
                }
            }
            animal->curBuoyIdx = best;
        }
        AnimalTargetX = camera->camPos.x - animal->position.x;
        AnimalTargetY = camera->camPos.z - animal->position.z;
        AnimalTargetZ = Normalize0_360(-Vec2ToAngleDeg(camera->field13_0x70, camera->field14_0x74));
        AnimalHeadingDelta = Normalize0_360(Vec2ToAngleDeg(animal->position.x - camera->camPos.x, -(animal->position.z - camera->camPos.z)));
        if (AnimalTargetX * AnimalTargetX + AnimalTargetY * AnimalTargetY > 4000.0f * 4000.0f ||
            (ABS(Normalize_Minus180_180(AnimalHeadingDelta - AnimalTargetZ)) > 100.0f &&
             AnimalTargetX * AnimalTargetX + AnimalTargetY * AnimalTargetY > 500.0f * 500.0f)) {
            AnimalTargetX = animal->position.x;
            AnimalTargetY = animal->position.z;
            AnimalMoveSpeed = Normalize0_360(180.0f - Vec2ToAngleDeg(camera->field13_0x70, camera->field14_0x74));
            angleIdx = (4096 / 360.0f) * AnimalMoveSpeed;
            animal->position.x = camera->camPos.x + 200.0f * SinTable[(angleIdx + 0x400) & 0xFFF];
            animal->position.z = camera->camPos.z + 200.0f * SinTable[angleIdx & 0xFFF];
            if (IsTutDolphinInBlockedArea(idx)) {
                animal->position.x = AnimalTargetX;
                animal->position.z = AnimalTargetY;
            }
        }
    }
    TutDolphinUndoMoveIfBlockedAhead(animal, oldX, oldY, oldZ);
    if (animal->animIdx == 1) {
        SpawnAnimalSplashParticle(animal);
    }
}

void UpdateDolphinAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];

    AnimalFollowBuoyPath(idx, AnimalDefinitions[animal->type].arrivalRadius);
    UpdateDolphinBehavior(idx);
    if (animal->animIdx == 1) {
        SpawnAnimalSplashParticle(animal);
    }
}

// Builds the matrices of the six parts of a dolphin from the frame of its animation
void UpdateDolphinAnimMatrices(s32 idx) {
    s32 i;
    AnimalStruct* animal = &Animals[idx];
    AnimData** anims = AnimalDefinitions[animal->type].anims;
    AnimFrame* frame;

    PSMTXConcat(CurViewMtx, animal->mtx, AnimalViewMtx);
    for (i = 0; i < 6; i++) {
        frame = &anims[animal->animIdx]->tracks[i]->frames[animal->animFrame];
        AnimalBoneMtx[0][2] = (1.0f / 127) * frame->dir[0];
        AnimalBoneMtx[1][2] = (1.0f / 127) * frame->dir[1];
        AnimalBoneMtx[2][2] = (1.0f / 127) * frame->dir[2];
        AnimalBoneMtx[0][1] = (1.0f / 127) * frame->up[0];
        AnimalBoneMtx[1][1] = (1.0f / 127) * frame->up[1];
        AnimalBoneMtx[2][1] = (1.0f / 127) * frame->up[2];
        AnimalBoneMtx[0][0] = AnimalBoneMtx[1][1] * AnimalBoneMtx[2][2] - AnimalBoneMtx[2][1] * AnimalBoneMtx[1][2];
        AnimalBoneMtx[1][0] = AnimalBoneMtx[2][1] * AnimalBoneMtx[0][2] - AnimalBoneMtx[0][1] * AnimalBoneMtx[2][2];
        AnimalBoneMtx[2][0] = AnimalBoneMtx[0][1] * AnimalBoneMtx[1][2] - AnimalBoneMtx[1][1] * AnimalBoneMtx[0][2];
        AnimalBoneMtx[0][3] = (1.0f / 16) * frame->pos[0];
        AnimalBoneMtx[1][3] = (1.0f / 16) * frame->pos[1];
        AnimalBoneMtx[2][3] = (1.0f / 16) * frame->pos[2];
        PSMTXConcat(AnimalViewMtx, AnimalBoneMtx, animal->mtxs[PlayerWindowToRender][i]);
    }
}

void UpdateFishAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    s32 angle = Normalize0_360(-Vec2ToAngleDeg(Cameras[0].field13_0x70, Cameras[0].field14_0x74));
    s32 camAngleIdx = (4096 / 360.0f) * angle;
    f32 circleRadius = 200.0f + (anotherRand() & 100U);
    f32 targetX;
    f32 targetZ;
    f32 playerRadius;
    s32 yawIdx;
    PAD_STACK(8);

    if (animal->field27_0xa0 == 0xFF) {
        switch (animal->state) {
        case 0:
            playerRadius = 300.0f + 10.0f * AnimalRefPlayerSpeed;
            targetX = animal->targetOffsetMaybe.x + playerRadius * SinTable[(camAngleIdx + 0x400) & 0xFFF];
            targetZ = animal->targetOffsetMaybe.z + playerRadius * SinTable[camAngleIdx & 0xFFF];
            targetX += AnimalRefPlayerPosX;
            targetZ += AnimalRefPlayerPosZ;
            if (animal->animIdx != 0 &&
                animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
                animal->animIdx = 0;
                animal->animFrame = 0;
            }
            break;
        case 1:
            targetX = animal->targetOffsetMaybe.x + circleRadius * SinTable[(camAngleIdx + 0x400) & 0xFFF];
            targetZ = animal->targetOffsetMaybe.z + circleRadius * SinTable[camAngleIdx & 0xFFF];
            targetX += LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x;
            targetZ += LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z;
            if (animal->animIdx != 0 &&
                animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
                animal->animIdx = 0;
                animal->animFrame = 0;
            }
            break;
        }
    } else {
        switch (animal->state) {
        case 0:
            playerRadius = 300.0f + 10.0f * AnimalRefPlayerSpeed;
            targetX = animal->targetOffsetMaybe.x + playerRadius * SinTable[(camAngleIdx + 0x400) & 0xFFF];
            targetZ = animal->targetOffsetMaybe.z + playerRadius * SinTable[camAngleIdx & 0xFFF];
            targetX += Animals[animal->field27_0xa0].position.x;
            targetZ += Animals[animal->field27_0xa0].position.z;
            break;
        case 1:
            targetX = animal->targetOffsetMaybe.x + circleRadius * SinTable[(camAngleIdx + 0x400) & 0xFFF];
            targetZ = animal->targetOffsetMaybe.z + circleRadius * SinTable[camAngleIdx & 0xFFF];
            targetX += Animals[animal->field27_0xa0].position.x;
            targetZ += Animals[animal->field27_0xa0].position.z;
            break;
        }
    }
    switch (animal->floatMode) {
    case 5:
        switch (animal->state) {
        case 0:
            angle = Normalize_Minus180_180(Vec2ToAngleDeg(targetX - animal->position.x, -(targetZ - animal->position.z)) - animal->yaw);
            AnimalMoveSpeed = animal->type == ORANGE_FISH ? 0.5f : AnimalMoveSpeed;
            AnimalMoveSpeed = animal->type == YELLOW_FISH ? 0.7f : AnimalMoveSpeed;
            AnimalMoveSpeed = animal->type == BLUE_YELLOW_FISH ? 1.0f : AnimalMoveSpeed;
            AnimalMoveSpeed = animal->type == TROUT ? 0.7f : AnimalMoveSpeed;
            if (angle > 0.0f) {
                animal->yaw = Normalize0_360(animal->yaw + AnimalMoveSpeed);
                animal->yaw = angle > 45.0f ? Normalize0_360(animal->yaw + 2.0f * AnimalMoveSpeed) : animal->yaw;
            } else {
                animal->yaw = Normalize0_360(animal->yaw - AnimalMoveSpeed);
                animal->yaw = angle < -45.0f ? Normalize0_360(animal->yaw - 2.0f * AnimalMoveSpeed) : animal->yaw;
            }
            angle = angle >= 0.0f ? angle : -angle;
            AnimalMoveSpeed = 10.0f * ((180.0f - angle) / 180.0f);
            AnimalHeadingDelta = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
            AnimalMoveSpeed = AnimalHeadingDelta + 0.1f * (AnimalMoveSpeed - AnimalHeadingDelta);
            yawIdx = (4096 / 360.0f) * animal->yaw;
            // TODO: nested assignment (a fakematch); as separate statements, velocity is reloaded from memory
            // and UpdateTutDolphinAnimal, UpdateFishAnimal and UpdateOrcaAnimal stop matching
            animal->position.x += animal->velocity.x = AnimalMoveSpeed * SinTable[(yawIdx + 0x400) & 0xFFF];
            animal->position.z += animal->velocity.z = AnimalMoveSpeed * SinTable[yawIdx & 0xFFF];
            if ((animal->position.x - AnimalRefPlayerPosX) * (animal->position.x - AnimalRefPlayerPosX) +
                    (animal->position.z - AnimalRefPlayerPosZ) * (animal->position.z - AnimalRefPlayerPosZ) <
                (500.0f * AnimalRefPlayerSpeed) * (500.0f * AnimalRefPlayerSpeed)) {
                animal->floatMode = 10;
                animal->floatMode = (AnimalRefPlayerPosX - animal->position.x) * (AnimalRefPlayerPosX - animal->position.x) +
                                            (AnimalRefPlayerPosZ - animal->position.z) * (AnimalRefPlayerPosZ - animal->position.z) >
                                        1000.0f * 1000.0f
                                    ? 5
                                    : animal->floatMode;
            }
            break;
        case 1:
            angle = Normalize_Minus180_180(Vec2ToAngleDeg(targetX - animal->position.x, -(targetZ - animal->position.z)) - animal->yaw);
            AnimalMoveSpeed = animal->type == ORANGE_FISH ? 0.5f : AnimalMoveSpeed;
            AnimalMoveSpeed = animal->type == YELLOW_FISH ? 0.7f : AnimalMoveSpeed;
            AnimalMoveSpeed = animal->type == BLUE_YELLOW_FISH ? 1.0f : AnimalMoveSpeed;
            AnimalMoveSpeed = animal->type == TROUT ? 0.7f : AnimalMoveSpeed;
            if (angle > 0.0f) {
                animal->yaw = Normalize0_360(animal->yaw + AnimalMoveSpeed);
                animal->yaw = angle > 45.0f ? Normalize0_360(animal->yaw + 2.0f * AnimalMoveSpeed) : animal->yaw;
            } else {
                animal->yaw = Normalize0_360(animal->yaw - AnimalMoveSpeed);
                animal->yaw = angle < -45.0f ? Normalize0_360(animal->yaw - 2.0f * AnimalMoveSpeed) : animal->yaw;
            }
            angle = angle >= 0.0f ? angle : -angle;
            AnimalMoveSpeed = 10.0f * ((180.0f - angle) / 180.0f);
            AnimalHeadingDelta = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
            AnimalMoveSpeed = AnimalHeadingDelta + 0.1f * (AnimalMoveSpeed - AnimalHeadingDelta);
            yawIdx = (4096 / 360.0f) * animal->yaw;
            // TODO: nested assignment (a fakematch); as separate statements, velocity is reloaded from memory
            // and UpdateTutDolphinAnimal, UpdateFishAnimal and UpdateOrcaAnimal stop matching
            animal->position.x += animal->velocity.x = AnimalMoveSpeed * SinTable[(yawIdx + 0x400) & 0xFFF];
            animal->position.z += animal->velocity.z = AnimalMoveSpeed * SinTable[yawIdx & 0xFFF];
            if ((targetX - AnimalRefPlayerPosX) * (targetX - AnimalRefPlayerPosX) +
                    (targetZ - AnimalRefPlayerPosZ) * (targetZ - AnimalRefPlayerPosZ) <
                animal->triggerRadius * animal->triggerRadius) {
                animal->curBuoyIdx = animal->nextBuoyIdx;
                animal->nextBuoyIdx = LoadedAnimalBuoys[animal->curBuoyIdx].nextBuoyIdx;
                animal->triggerRadius = LoadedAnimalBuoys[animal->curBuoyIdx].triggerRadius;
                animal->state = LoadedAnimalBuoys[animal->curBuoyIdx].animIdx;
            }
            if ((animal->position.x - AnimalRefPlayerPosX) * (animal->position.x - AnimalRefPlayerPosX) +
                    (animal->position.z - AnimalRefPlayerPosZ) * (animal->position.z - AnimalRefPlayerPosZ) <
                (500.0f * AnimalRefPlayerSpeed) * (500.0f * AnimalRefPlayerSpeed)) {
                animal->floatMode = 10;
                animal->floatMode = (AnimalRefPlayerPosX - animal->position.x) * (AnimalRefPlayerPosX - animal->position.x) +
                                            (AnimalRefPlayerPosZ - animal->position.z) * (AnimalRefPlayerPosZ - animal->position.z) >
                                        1000.0f * 1000.0f
                                    ? 5
                                    : animal->floatMode;
            }
            break;
        }
        break;
    case 10:
        angle = Normalize_Minus180_180(180.0f + (Vec2ToAngleDeg(AnimalRefPlayerPosX - animal->position.x, -(AnimalRefPlayerPosZ - animal->position.z)) - animal->yaw));
        AnimalMoveSpeed = animal->type == ORANGE_FISH ? 0.5f : AnimalMoveSpeed;
        AnimalMoveSpeed = animal->type == YELLOW_FISH ? 0.7f : AnimalMoveSpeed;
        AnimalMoveSpeed = animal->type == BLUE_YELLOW_FISH ? 1.0f : AnimalMoveSpeed;
        AnimalMoveSpeed = animal->type == TROUT ? 0.7f : AnimalMoveSpeed;
        if (angle > 0.0f) {
            animal->yaw = Normalize0_360(animal->yaw + 3.0f * AnimalMoveSpeed);
            animal->yaw = angle > 45.0f ? Normalize0_360(animal->yaw + 6.0f * AnimalMoveSpeed) : animal->yaw;
        } else {
            animal->yaw = Normalize0_360(animal->yaw - 3.0f * AnimalMoveSpeed);
            animal->yaw = angle < -45.0f ? Normalize0_360(animal->yaw - 6.0f * AnimalMoveSpeed) : animal->yaw;
        }
        angle = angle >= 0.0f ? angle : -angle;
        AnimalMoveSpeed = 25.0f * ((180.0f - angle) / 180.0f);
        AnimalHeadingDelta = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
        AnimalMoveSpeed = AnimalHeadingDelta + 0.1f * (AnimalMoveSpeed - AnimalHeadingDelta);
        yawIdx = (4096 / 360.0f) * animal->yaw;
        // TODO: nested assignment (a fakematch); as separate statements, velocity is reloaded from memory
        // and UpdateTutDolphinAnimal, UpdateFishAnimal and UpdateOrcaAnimal stop matching
        animal->position.x += animal->velocity.x = AnimalMoveSpeed * SinTable[(yawIdx + 0x400) & 0xFFF];
        animal->position.z += animal->velocity.z = AnimalMoveSpeed * SinTable[yawIdx & 0xFFF];
        animal->floatMode = (AnimalRefPlayerPosX - animal->position.x) * (AnimalRefPlayerPosX - animal->position.x) +
                                    (AnimalRefPlayerPosZ - animal->position.z) * (AnimalRefPlayerPosZ - animal->position.z) >
                                1000.0f * 1000.0f
                            ? 5
                            : animal->floatMode;
        break;
    }
}

void UpdateFishCullingAndMatrices(s32 idx) {
    s32 i;
    s16 numParts;
    AnimalStruct* animal = &Animals[idx];
    AnimData* anim;
    AnimFrame* frame;

    if (IsPointCulledForPlayer_XZ(PlayerWindowToRender, animal->position.x, animal->position.z)) {
        animal->visibilityPerPlayer[PlayerWindowToRender] = -1;
        return;
    }
    animal->visibilityPerPlayer[PlayerWindowToRender] = 0;
    numParts = animal->numParts;
    anim = AnimalDefinitions[animal->type].anims[animal->animIdx];
    PSMTXConcat(CurViewMtx, animal->mtx, AnimalViewMtx);
    for (i = 0; i < numParts; i++) {
        frame = &anim->tracks[i]->frames[animal->animFrame];
        AnimalBoneMtx[0][2] = (1.0f / 127) * frame->dir[0];
        AnimalBoneMtx[1][2] = (1.0f / 127) * frame->dir[1];
        AnimalBoneMtx[2][2] = (1.0f / 127) * frame->dir[2];
        AnimalBoneMtx[0][1] = (1.0f / 127) * frame->up[0];
        AnimalBoneMtx[1][1] = (1.0f / 127) * frame->up[1];
        AnimalBoneMtx[2][1] = (1.0f / 127) * frame->up[2];
        AnimalBoneMtx[0][0] = AnimalBoneMtx[1][1] * AnimalBoneMtx[2][2] - AnimalBoneMtx[2][1] * AnimalBoneMtx[1][2];
        AnimalBoneMtx[1][0] = AnimalBoneMtx[2][1] * AnimalBoneMtx[0][2] - AnimalBoneMtx[0][1] * AnimalBoneMtx[2][2];
        AnimalBoneMtx[2][0] = AnimalBoneMtx[0][1] * AnimalBoneMtx[1][2] - AnimalBoneMtx[1][1] * AnimalBoneMtx[0][2];
        AnimalBoneMtx[0][3] = (1.0f / 16) * frame->pos[0];
        AnimalBoneMtx[1][3] = (1.0f / 16) * frame->pos[1];
        AnimalBoneMtx[2][3] = (1.0f / 16) * frame->pos[2];
        PSMTXConcat(AnimalViewMtx, AnimalBoneMtx, animal->mtxs[PlayerWindowToRender][i]);
    }
}

void UpdateAnimalCullingAndAnimMatrices(s32 idx) {
    AnimData** anims;
    AnimalStruct* animal = &Animals[idx];
    s16 type = animal->type;
    s16 i;
    AnimFrame* frame;

    if (IsPointCulledForPlayer_XYZ(PlayerWindowToRender, animal->position.x, animal->position.y, animal->position.z)) {
        animal->visibilityPerPlayer[PlayerWindowToRender] = -1;
        return;
    }
    animal->visibilityPerPlayer[PlayerWindowToRender] = 0;
    if (animal->floatMode == 0 || animal->floatMode == 1) {
        animal->numParts = animal->type == DUCK ? 3 : 1;
    } else {
        animal->numParts = AnimalDefinitions[type].numMtxs_0xa;
    }
    anims = AnimalDefinitions[type].anims;
    PSMTXConcat(CurViewMtx, animal->mtx, AnimalViewMtx);
    if (animal->reflectLODmode != 0) {
        PSMTXConcat(WaterReflectionViewMtx, animal->mtx, AnimalReflectionViewMtx);
    }
    for (i = 0; i < animal->numParts; i++) {
        frame = &anims[animal->animIdx]->tracks[i]->frames[animal->animFrame];
        AnimalBoneMtx[0][2] = (1.0f / 127) * frame->dir[0];
        AnimalBoneMtx[1][2] = (1.0f / 127) * frame->dir[1];
        AnimalBoneMtx[2][2] = (1.0f / 127) * frame->dir[2];
        AnimalBoneMtx[0][1] = (1.0f / 127) * frame->up[0];
        AnimalBoneMtx[1][1] = (1.0f / 127) * frame->up[1];
        AnimalBoneMtx[2][1] = (1.0f / 127) * frame->up[2];
        AnimalBoneMtx[0][0] = AnimalBoneMtx[1][1] * AnimalBoneMtx[2][2] - AnimalBoneMtx[2][1] * AnimalBoneMtx[1][2];
        AnimalBoneMtx[1][0] = AnimalBoneMtx[2][1] * AnimalBoneMtx[0][2] - AnimalBoneMtx[0][1] * AnimalBoneMtx[2][2];
        AnimalBoneMtx[2][0] = AnimalBoneMtx[0][1] * AnimalBoneMtx[1][2] - AnimalBoneMtx[1][1] * AnimalBoneMtx[0][2];
        AnimalBoneMtx[0][3] = (1.0f / 16) * frame->pos[0];
        AnimalBoneMtx[1][3] = (1.0f / 16) * frame->pos[1];
        AnimalBoneMtx[2][3] = (1.0f / 16) * frame->pos[2];
        PSMTXConcat(AnimalViewMtx, AnimalBoneMtx, animal->mtxs[PlayerWindowToRender][i]);
        if (animal->reflectLODmode != 0) {
            PSMTXConcat(AnimalReflectionViewMtx, AnimalBoneMtx, animal->reflectionMtxs[PlayerWindowToRender][i]);
        }
    }
}

void UpdateDefaultAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    AnimData** anims = AnimalDefinitions[animal->type].anims;

    UpdateAnimalBuoyancy(animal);
    AnimalFollowBuoyPath(idx, AnimalDefinitions[animal->type].arrivalRadius);
    if (animal->animChangeStateMaybe == -1 && anims != NULL) {
        AnimTrack* track = anims[animal->animIdx]->tracks[0];

        if (animal->animIdx != animal->state && animal->animFrame >= track->numFrames - 1) {
            animal->animIdx = animal->state;
            animal->animFrame = 0;
            animal->animChangeStateMaybe = 0;
        }
    }
}

// fabricated
static inline BOOL IsPlayerWithin(AnimalStruct* animal, f32 radius) {
    return (animal->position.x - AnimalRefPlayerPosX) * (animal->position.x - AnimalRefPlayerPosX)
               + (animal->position.z - AnimalRefPlayerPosZ) * (animal->position.z - AnimalRefPlayerPosZ)
           < radius * radius;
}

void UpdateObjectAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    AnimData** anims = AnimalDefinitions[animal->type].anims;

    UpdateAnimalBuoyancy(animal);
    AnimalFollowBuoyPath(idx, AnimalDefinitions[animal->type].arrivalRadius);
    if (animal->type == HARBOR_FALLING_CRATE) {
        if (animal->animFrame == 1) {
            SoundStackPushAtPosition(8000.0f, 2500.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0x93, 1);
            if (PitCrewVoiceEnabledMaybe != 0) {
                QueueVoiceSfx(0x1B, 0, 0xFFFF, 5, 0, 0);
            }
        } else if (animal->animIdx == 0 && animal->animFrame == animal->splashFrame) {
            Vec pos;
            Vec params = { 0.5f, 1.0f, 600.0f };

            SoundStackPushAtPosition(8000.0f, 3500.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0x94, 0x109);
            pos.x = animal->position.x;
            pos.y = CurrentWaterLevel;
            pos.z = animal->position.z;
            PSCreate(PSDescriptorsByType[5], &pos, &params);
            CreateWake(animal->position.x, animal->position.z, 190, 20, 150, 30, 1100);
        }
    } else if (animal->type == LAKE_FALLING_TREE) {
        if (animal->animFrame == 1) {
            if (GameKind.difficulty == 1) {
                SoundStackPushAtPosition(8000.0f, 2500.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                         &animal->velocity.z, 0xB3, 0x109);
                if (PitCrewVoiceEnabledMaybe != 0) {
                    QueueVoiceSfx(0x1B, 0, 0xFFFF, 5, 0, 0);
                }
            }
        } else if (animal->animIdx == 1 && animal->animFrame == animal->splashFrame) {
            Vec pos;
            Vec params = { 1.0f, 250.0f, 250.0f };

            pos.x = animal->position.x;
            pos.y = CurrentWaterLevel;
            pos.z = -320.0f + animal->position.z;
            PSCreate(PSDescriptorsByType[5], &pos, &params);
            SoundStackPushAtPosition(8000.0f, 1500.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0x94, 0x109);
        }
    } else if (animal->type == FOLLOWER_TROUT) {
        if (animal->animIdx == 0 && (animal->animFrame == 12 || animal->animFrame == 25)) {
            Vec pos;
            Vec params = { 1.0f, 30.0f, 30.0f };

            pos.x = animal->position.x;
            pos.y = CurrentWaterLevel;
            pos.z = animal->position.z;
            PSCreate(PSDescriptorsByType[5], &pos, &params);
        }
    } else if (animal->type == SLIDING_PENGUIN) {
        if (animal->animIdx == 1 && animal->animFrame == animal->splashFrame) {
            Vec pos;
            Vec params = { 1.0f, 40.0f, 40.0f };

            pos.x = animal->position.x;
            pos.y = CurrentWaterLevel;
            pos.z = animal->position.z;
            PSCreate(PSDescriptorsByType[5], &pos, &params);
        }
    } else if (animal->type == SWORDFISH) {
        if (animal->animIdx == 0) {
            if (animal->animFrame == 7) {
                Vec pos;
                Vec params = { 1.0f, 40.0f, 40.0f };

                pos.x = animal->position.x;
                pos.y = CurrentWaterLevel;
                pos.z = animal->position.z;
                PSCreate(PSDescriptorsByType[5], &pos, &params);
            } else if (animal->animFrame == 35) {
                Vec pos;
                Vec params = { 1.0f, 75.0f, 75.0f };

                pos.x = animal->position.x;
                pos.y = CurrentWaterLevel;
                pos.z = animal->position.z;
                PSCreate(PSDescriptorsByType[5], &pos, &params);
            }
        }
    } else if (animal->animIdx == 0) {
        if (animal->animFrame == 1) {
            s32 sfx = 0x8C;

            if (animal->type == 15 || animal->type == ICEBERG_NORMAL || animal->type == ICEBERG_HARD
                || animal->type == ICEBERG_HARD_STORMY_2) {
                sfx = 0x8D;
            }
            SoundStackPushAtPosition(15000.0f, 8000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, sfx, 0x109);
            if (PitCrewVoiceEnabledMaybe != 0) {
                QueueVoiceSfx(0x1B, 0, 0xFFFF, 0, 1, 0);
            }
        } else if (animal->animFrame == animal->splashFrame) {
            Vec pos;
            Vec params = { 1.0f, 500.0f, 500.0f };

            s32 sfx = 0x94 + ((animal->type - 15) & 1);

            SoundStackPushAtPosition(8000.0f, 3500.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, sfx, 0x109);
            pos.x = animal->position.x;
            pos.y = CurrentWaterLevel;
            pos.z = animal->position.z;
            PSCreate(PSDescriptorsByType[5], &pos, &params);
            CreateWake(animal->position.x, animal->position.z, 190, 25, 250, 56, 1500);
        }
    }
    if (animal->animChangeStateMaybe == -1 && anims != NULL) {
        AnimTrack* track = anims[animal->animIdx]->tracks[0];

        if (animal->animIdx != animal->state && animal->animFrame >= track->numFrames - 1) {
            animal->animIdx = animal->state;
            animal->animFrame = 0;
            animal->animChangeStateMaybe = 0;
        }
    }
}

void UpdateAnimalCullingAndMatrices_PointCull(s32 idx) {
    AnimData** anims;
    s16 i;
    s16 numParts;
    AnimalStruct* animal = &Animals[idx];
    AnimFrame* frame;

    if (IsPointCulledForPlayer_XYZNoFacing(PlayerWindowToRender, animal->position.x, animal->position.y, animal->position.z)) {
        animal->visibilityPerPlayer[PlayerWindowToRender] = -1;
        return;
    }
    animal->visibilityPerPlayer[PlayerWindowToRender] = 0;
    PSMTXConcat(CurViewMtx, animal->mtx, AnimalViewMtx);
    if (animal->reflectLODmode != 0) {
        PSMTXConcat(WaterReflectionViewMtx, animal->mtx, AnimalReflectionViewMtx);
    }
    anims = AnimalDefinitions[animal->type].anims;
    if (anims == NULL) {
        PSMTXCopy(AnimalViewMtx, *animal->mtxs[PlayerWindowToRender]);
        if (animal->reflectLODmode != 0) {
            PSMTXCopy(AnimalReflectionViewMtx, *animal->reflectionMtxs[PlayerWindowToRender]);
        }
        return;
    }
    numParts = animal->numParts;
    for (i = 0; i < numParts; i++) {
        frame = &anims[animal->animIdx]->tracks[i]->frames[animal->animFrame];
        AnimalBoneMtx[0][2] = (1.0f / 127) * frame->dir[0];
        AnimalBoneMtx[1][2] = (1.0f / 127) * frame->dir[1];
        AnimalBoneMtx[2][2] = (1.0f / 127) * frame->dir[2];
        AnimalBoneMtx[0][1] = (1.0f / 127) * frame->up[0];
        AnimalBoneMtx[1][1] = (1.0f / 127) * frame->up[1];
        AnimalBoneMtx[2][1] = (1.0f / 127) * frame->up[2];
        AnimalBoneMtx[0][0] = AnimalBoneMtx[1][1] * AnimalBoneMtx[2][2] - AnimalBoneMtx[2][1] * AnimalBoneMtx[1][2];
        AnimalBoneMtx[1][0] = AnimalBoneMtx[2][1] * AnimalBoneMtx[0][2] - AnimalBoneMtx[0][1] * AnimalBoneMtx[2][2];
        AnimalBoneMtx[2][0] = AnimalBoneMtx[0][1] * AnimalBoneMtx[1][2] - AnimalBoneMtx[1][1] * AnimalBoneMtx[0][2];
        AnimalBoneMtx[0][3] = (1.0f / 16) * frame->pos[0];
        AnimalBoneMtx[1][3] = (1.0f / 16) * frame->pos[1];
        AnimalBoneMtx[2][3] = (1.0f / 16) * frame->pos[2];
        PSMTXConcat(AnimalViewMtx, AnimalBoneMtx, animal->mtxs[PlayerWindowToRender][i]);
        if (animal->reflectLODmode != 0) {
            PSMTXConcat(AnimalReflectionViewMtx, AnimalBoneMtx, animal->reflectionMtxs[PlayerWindowToRender][i]);
        }
    }
}

void UpdateAnimalCullingAndMatrices_AABBCull(s32 idx) {
    Vec a;
    Vec b;
    Vec c;
    Vec d;
    AnimalStruct* animal = &Animals[idx];
    s16 type = animal->type;
    BinObj* obj = AnimalQvStructArray[type].scenePtr->objectPtrArray[0];
    s16 i;
    s16 numParts;
    AnimData** anims;
    AnimFrame* frame;
    PAD_STACK(4);

    b.x = obj->aabb.maxX;
    b.y = obj->aabb.minY;
    b.z = obj->aabb.minZ;
    c.x = obj->aabb.minX;
    c.y = obj->aabb.maxY;
    c.z = obj->aabb.maxZ;
    PSMTXMultVec(animal->mtx, (Vec*)&obj->aabb.minX, &a);
    PSMTXMultVec(animal->mtx, (Vec*)&obj->aabb.maxX, &d);
    PSMTXMultVec(animal->mtx, &b, &b);
    PSMTXMultVec(animal->mtx, &c, &c);
    if (AreFourPointsInHiddenCells(PlayerWindowToRender, &a, &b, &c, &d)) {
        if (!(VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (animal->position.z - CourseCenterZ)) >> 11]
              & (1 << ((s32)(32768.0f + (animal->position.x - CourseCenterXZ)) >> 11)))) {
            animal->visibilityPerPlayer[PlayerWindowToRender] = -1;
            return;
        }
    }
    animal->visibilityPerPlayer[PlayerWindowToRender] = 0;
    PSMTXConcat(CurViewMtx, animal->mtx, AnimalViewMtx);
    if (animal->reflectLODmode != 0) {
        PSMTXConcat(WaterReflectionViewMtx, animal->mtx, AnimalReflectionViewMtx);
    }
    anims = AnimalDefinitions[type].anims;
    if (anims == NULL) {
        PSMTXCopy(AnimalViewMtx, *animal->mtxs[PlayerWindowToRender]);
        if (animal->reflectLODmode != 0) {
            PSMTXCopy(AnimalReflectionViewMtx, *animal->reflectionMtxs[PlayerWindowToRender]);
        }
        return;
    }
    numParts = animal->numParts;
    for (i = 0; i < numParts; i++) {
        frame = &anims[animal->animIdx]->tracks[i]->frames[animal->animFrame];
        AnimalBoneMtx[0][2] = (1.0f / 127) * frame->dir[0];
        AnimalBoneMtx[1][2] = (1.0f / 127) * frame->dir[1];
        AnimalBoneMtx[2][2] = (1.0f / 127) * frame->dir[2];
        AnimalBoneMtx[0][1] = (1.0f / 127) * frame->up[0];
        AnimalBoneMtx[1][1] = (1.0f / 127) * frame->up[1];
        AnimalBoneMtx[2][1] = (1.0f / 127) * frame->up[2];
        AnimalBoneMtx[0][0] = AnimalBoneMtx[1][1] * AnimalBoneMtx[2][2] - AnimalBoneMtx[2][1] * AnimalBoneMtx[1][2];
        AnimalBoneMtx[1][0] = AnimalBoneMtx[2][1] * AnimalBoneMtx[0][2] - AnimalBoneMtx[0][1] * AnimalBoneMtx[2][2];
        AnimalBoneMtx[2][0] = AnimalBoneMtx[0][1] * AnimalBoneMtx[1][2] - AnimalBoneMtx[1][1] * AnimalBoneMtx[0][2];
        AnimalBoneMtx[0][3] = (1.0f / 16) * frame->pos[0];
        AnimalBoneMtx[1][3] = (1.0f / 16) * frame->pos[1];
        AnimalBoneMtx[2][3] = (1.0f / 16) * frame->pos[2];
        PSMTXConcat(AnimalViewMtx, AnimalBoneMtx, animal->mtxs[PlayerWindowToRender][i]);
        if (animal->reflectLODmode != 0) {
            PSMTXConcat(AnimalReflectionViewMtx, AnimalBoneMtx, animal->reflectionMtxs[PlayerWindowToRender][i]);
        }
    }
}

void UpdateAnimalBuoyancy(AnimalStruct* animal) {
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    Vec edge1;
    Vec edge2;
    Vec normal;
    BinObj* obj;
    f32 depth;
    f32 y1;
    f32 y2;
    f32 y3;
    f32 targetY;
    f32 dy;
    f32 dist;
    s16 type = animal->type;
    PAD_STACK(0x10);

    if (AnimalDefinitions[type].field3_0xe == 1 && animal->floatMode != 1
        && (animal->position.y <= CurrentWaterLevel
            || IsPlayerWithin(animal, animal->triggerRadius))) {
        animal->floatMode = 1;
    }
    if (animal->floatMode == 101) {
        animal->position.y = CurrentWaterLevel;
    } else if (animal->floatMode == 1) {
        animal->velocity.y = 0.8f * animal->velocity.y - 4.0f;
        depth = AnimalWaterHeight - animal->position.y;
        if (depth > 0.0f) {
            if (depth > 40.0f) {
                depth = 40.0f;
            }
            animal->velocity.y += 0.3f * depth;
        }
        animal->position.y += animal->velocity.y;
    } else if (animal->floatMode == 100) {
        obj = AnimalQvStructArray[animal->type].scenePtr->objectPtrArray[0];
        animal->velocity.y = 0.8f * animal->velocity.y - 4.0f;
        depth = AnimalWaterHeight - animal->position.y;
        if (depth > 0.0f) {
            if (depth > 40.0f) {
                depth = 40.0f;
            }
            animal->velocity.y += 0.3f * depth;
        }
        animal->position.y += animal->velocity.y;
        y1 = animal->samplePoint1.y;
        y2 = animal->samplePoint2.y;
        y3 = animal->samplePoint3.y;
        animal->samplePoint1.x = obj->aabb.minX;
        animal->samplePoint1.y = 0.0f;
        animal->samplePoint1.z = obj->aabb.minZ;
        animal->samplePoint2.x = obj->aabb.maxX;
        animal->samplePoint2.y = 0.0f;
        animal->samplePoint2.z = obj->aabb.minZ;
        animal->samplePoint3.x = 0.5f * (obj->aabb.minX + obj->aabb.maxX);
        animal->samplePoint3.y = 0.0f;
        animal->samplePoint3.z = obj->aabb.maxZ;
        PSMTXMultVec(animal->mtx, &animal->samplePoint1, &animal->samplePoint1);
        PSMTXMultVec(animal->mtx, &animal->samplePoint2, &animal->samplePoint2);
        PSMTXMultVec(animal->mtx, &animal->samplePoint3, &animal->samplePoint3);
        animal->samplePoint1.y = y1;
        animal->samplePoint2.y = y2;
        animal->samplePoint3.y = y3;
        animal->samplePoint1VelY = 0.8f * animal->samplePoint1VelY - 4.0f;
        depth = (CurrentWaterLevel + GetWaveHeightAt(animal->samplePoint1.x, animal->samplePoint1.z)) - animal->samplePoint1.y;
        if (depth > 0.0f) {
            animal->samplePoint1VelY += 0.3f * (depth > 40.0f ? 40.0f : depth);
        }
        animal->samplePoint1.y += animal->samplePoint1VelY;
        animal->samplePoint2VelY = 0.8f * animal->samplePoint2VelY - 4.0f;
        depth = (CurrentWaterLevel + GetWaveHeightAt(animal->samplePoint2.x, animal->samplePoint2.z)) - animal->samplePoint2.y;
        if (depth > 0.0f) {
            animal->samplePoint2VelY += 0.3f * (depth > 40.0f ? 40.0f : depth);
        }
        animal->samplePoint2.y += animal->samplePoint2VelY;
        animal->samplePoint3VelY = 0.8f * animal->samplePoint3VelY - 4.0f;
        depth = (CurrentWaterLevel + GetWaveHeightAt(animal->samplePoint3.x, animal->samplePoint3.z)) - animal->samplePoint3.y;
        if (depth > 0.0f) {
            animal->samplePoint3VelY += 0.3f * (depth > 40.0f ? 40.0f : depth);
        }
        animal->samplePoint3.y += animal->samplePoint3VelY;
        edge1.x = animal->samplePoint2.x - animal->samplePoint3.x;
        edge1.y = animal->samplePoint2.y - animal->samplePoint3.y;
        edge1.z = animal->samplePoint2.z - animal->samplePoint3.z;
        edge2.x = animal->samplePoint1.x - animal->samplePoint3.x;
        edge2.y = animal->samplePoint1.y - animal->samplePoint3.y;
        edge2.z = animal->samplePoint1.z - animal->samplePoint3.z;
        PSVECCrossProduct(&edge1, &edge2, &normal);
        animal->upMaybe.x = normal.x;
        animal->upMaybe.y = normal.y;
        animal->upMaybe.z = normal.z;
        edge2.x = animal->samplePoint2.x - animal->samplePoint1.x;
        edge2.y = animal->samplePoint2.y - animal->samplePoint1.y;
        edge2.z = animal->samplePoint2.z - animal->samplePoint1.z;
        PSVECCrossProduct(&edge2, &normal, &edge1);
        animal->forwardMaybe.x = edge1.x;
        animal->forwardMaybe.y = edge1.y;
        animal->forwardMaybe.z = edge1.z;
    } else {
        if (type == MANTA_RAY) {
            targetY = CurrentWaterLevel + LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.y - 70.0f;
        } else {
            targetY = LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.y;
        }
        if (ABS(animal->position.y - targetY) > 5.0f) {
            dy = targetY - animal->position.y;
            dist = sqrtf((animal->position.x - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) * (animal->position.x - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x)
                         + (animal->position.z - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z) * (animal->position.z - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z));
            animal->position.y += dist ? dy * (animal->targetSpeed / dist) : 0.05f * dy;
        }
    }
}

void UpdatePenguinAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];

    if (animal->floatMode == 0) {
        AnimalFollowBuoyPath(idx, AnimalDefinitions[animal->type].arrivalRadius);
        UpdateAnimalBuoyancy(animal);
        UpdatePenguinAnimFromState(idx);
    }
}

void UpdatePenguinCullingAndMatrices(s32 idx) {
    s32 i;
    AnimalStruct* animal = &Animals[idx];
    AnimData** anims = AnimalDefinitions[animal->type].anims;
    AnimFrame* frame;

    if (IsPointCulledForPlayer_XYZ(PlayerWindowToRender, animal->position.x, animal->position.y, animal->position.z)) {
        animal->visibilityPerPlayer[PlayerWindowToRender] = -1;
        return;
    }
    animal->visibilityPerPlayer[PlayerWindowToRender] = 0;
    PSMTXConcat(CurViewMtx, animal->mtx, AnimalViewMtx);
    for (i = 0; i < 6; i++) {
        frame = &anims[animal->animIdx]->tracks[i]->frames[animal->animFrame];
        AnimalBoneMtx[0][2] = (1.0f / 127) * frame->dir[0];
        AnimalBoneMtx[1][2] = (1.0f / 127) * frame->dir[1];
        AnimalBoneMtx[2][2] = (1.0f / 127) * frame->dir[2];
        AnimalBoneMtx[0][1] = (1.0f / 127) * frame->up[0];
        AnimalBoneMtx[1][1] = (1.0f / 127) * frame->up[1];
        AnimalBoneMtx[2][1] = (1.0f / 127) * frame->up[2];
        AnimalBoneMtx[0][0] = AnimalBoneMtx[1][1] * AnimalBoneMtx[2][2] - AnimalBoneMtx[2][1] * AnimalBoneMtx[1][2];
        AnimalBoneMtx[1][0] = AnimalBoneMtx[2][1] * AnimalBoneMtx[0][2] - AnimalBoneMtx[0][1] * AnimalBoneMtx[2][2];
        AnimalBoneMtx[2][0] = AnimalBoneMtx[0][1] * AnimalBoneMtx[1][2] - AnimalBoneMtx[1][1] * AnimalBoneMtx[0][2];
        AnimalBoneMtx[0][3] = (1.0f / 16) * frame->pos[0];
        AnimalBoneMtx[1][3] = (1.0f / 16) * frame->pos[1];
        AnimalBoneMtx[2][3] = (1.0f / 16) * frame->pos[2];
        PSMTXConcat(AnimalViewMtx, AnimalBoneMtx, animal->mtxs[PlayerWindowToRender][i]);
    }
}

void UpdateOrcaAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    f32 angle;
    s32 angleIdx;
    f32 distSq;
    s32 yawIdx;

    if (animal->field27_0xa0 != 0xFF) {
        AnimalTargetY = Animals[animal->field27_0xa0].yaw - 180.0f;
        animal->curBuoyIdx = Animals[animal->field27_0xa0].curBuoyIdx;
        animal->nextBuoyIdx = Animals[animal->field27_0xa0].nextBuoyIdx;
        switch (idx - animal->field27_0xa0) {
        case 1:
            angleIdx = (4096 / 360.0f) * (AnimalTargetY - 20.0f);
            AnimalTargetX = Animals[animal->field27_0xa0].position.x + SinTable[(angleIdx + 0x400) & 0xFFF] * (400.0f + 200.0f * SinTable[(AnimalFrameCounter * 2) & 0xFFF]);
            AnimalTargetZ = Animals[animal->field27_0xa0].position.z + SinTable[angleIdx & 0xFFF] * (400.0f + 200.0f * SinTable[(AnimalFrameCounter * 2) & 0xFFF]);
            switch (Animals[animal->field27_0xa0].state) {
            case 0:
                if (Animals[animal->field27_0xa0].stateTimer == 50) {
                    animal->state = 0;
                    animal->stateTimer = 0;
                }
                break;
            case 3:
                if (Animals[animal->field27_0xa0].stateTimer == 50) {
                    animal->state = 3;
                    animal->stateTimer = 0;
                }
                break;
            case 6:
                if (Animals[animal->field27_0xa0].stateTimer == 50) {
                    animal->state = 6;
                    animal->stateTimer = 0;
                }
                break;
            case 1:
                if (Animals[animal->field27_0xa0].stateTimer == 50) {
                    animal->state = 1;
                    animal->stateTimer = 0;
                }
                break;
            case 4:
                if (Animals[animal->field27_0xa0].stateTimer == 50) {
                    animal->state = 4;
                    animal->stateTimer = 0;
                }
                break;
            }
            break;
        case 2:
            angleIdx = (4096 / 360.0f) * (20.0f + AnimalTargetY);
            AnimalTargetX = Animals[animal->field27_0xa0].position.x + SinTable[(angleIdx + 0x400) & 0xFFF] * (400.0f + 200.0f * SinTable[(AnimalFrameCounter * 2) & 0xFFF]);
            AnimalTargetZ = Animals[animal->field27_0xa0].position.z + SinTable[angleIdx & 0xFFF] * (400.0f + 200.0f * SinTable[(AnimalFrameCounter * 2) & 0xFFF]);
            switch (Animals[animal->field27_0xa0].state) {
            case 0:
                if (Animals[animal->field27_0xa0].stateTimer == 55) {
                    animal->state = 0;
                    animal->stateTimer = 0;
                }
                break;
            case 3:
                if (Animals[animal->field27_0xa0].stateTimer == 55) {
                    animal->state = 3;
                    animal->stateTimer = 0;
                }
                break;
            case 6:
                if (Animals[animal->field27_0xa0].stateTimer == 55) {
                    animal->state = 6;
                    animal->stateTimer = 0;
                }
                break;
            case 1:
                if (Animals[animal->field27_0xa0].stateTimer == 55) {
                    animal->state = 1;
                    animal->stateTimer = 0;
                }
                break;
            case 4:
                if (Animals[animal->field27_0xa0].stateTimer == 55) {
                    animal->state = 4;
                    animal->stateTimer = 0;
                }
                break;
            }
            break;
        }
        animal->targetSpeed = sqrtf((AnimalTargetX - animal->position.x) * (AnimalTargetX - animal->position.x) +
                                    (AnimalTargetZ - animal->position.z) * (AnimalTargetZ - animal->position.z)) /
                              10.0f;
        animal->targetSpeed = animal->targetSpeed > 80.0f ? 80.0f : animal->targetSpeed;
        angle = Vec2ToAngleDeg(AnimalTargetX - animal->position.x, -(AnimalTargetZ - animal->position.z));
        AnimalHeadingDelta = Normalize_Minus180_180(angle - animal->yaw);
        if (AnimalHeadingDelta >= 2.0f) {
            animal->yaw = Normalize0_360(animal->yaw + 2.0f);
            animal->yaw = AnimalHeadingDelta > 45.0f ? Normalize0_360(animal->yaw + 5.0f) : animal->yaw;
        }
        if (AnimalHeadingDelta <= -2.0f) {
            animal->yaw = Normalize0_360(animal->yaw - 2.0f);
            animal->yaw = AnimalHeadingDelta < -45.0f ? Normalize0_360(animal->yaw - 5.0f) : animal->yaw;
        }
        if (ABS(AnimalHeadingDelta) < 2.0f) {
            animal->yaw = Normalize0_360(angle);
        }
        animal->roll = 0.0f;
        AnimalCurSpeed = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
        AnimalMoveSpeed = AnimalCurSpeed + 0.15f * (animal->targetSpeed * ((180.0f - ABS(AnimalHeadingDelta)) / 180.0f) - AnimalCurSpeed);
        yawIdx = (4096 / 360.0f) * animal->yaw;
        // TODO: nested assignment (a fakematch); as separate statements, velocity is reloaded from memory
        // and UpdateTutDolphinAnimal, UpdateFishAnimal and UpdateOrcaAnimal stop matching
        animal->position.x += animal->velocity.x = AnimalMoveSpeed * SinTable[(yawIdx + 0x400) & 0xFFF];
        animal->position.z += animal->velocity.z = AnimalMoveSpeed * SinTable[yawIdx & 0xFFF];
        UpdateAnimalBuoyancy(animal);
        UpdateOrcaBehavior(idx);
    } else if (animal->floatMode == 0) {
        AnimalFollowBuoyPath(idx, AnimalDefinitions[animal->type].arrivalRadius);
        distSq = (animal->position.x - AnimalRefPlayerPosX) * (animal->position.x - AnimalRefPlayerPosX) +
                 (animal->position.z - AnimalRefPlayerPosZ) * (animal->position.z - AnimalRefPlayerPosZ);
        if (animal->state > 2 && animal->state < 6 && distSq < 4000.0f * 4000.0f) {
            animal->state = 5;
            LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.y -= 200.0f;
            UpdateAnimalBuoyancy(animal);
            LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.y += 200.0f;
        } else {
            UpdateAnimalBuoyancy(animal);
        }
        UpdateOrcaBehavior(idx);
    }
}

void UpdateYellowHeliAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];

    if (animal->floatMode == 0) {
        AnimalFollowBuoyPath(idx, AnimalDefinitions[animal->type].arrivalRadius);
        UpdateYellowHeliAltitude(idx);
    }
}

void UpdateYellowHeliCullingAndMatrices(s32 idx) {
    AnimalStruct* animal = &Animals[idx];

    if (IsPointBehindCamera(PlayerWindowToRender, animal->position.x, animal->position.z)) {
        animal->visibilityPerPlayer[PlayerWindowToRender] = -1;
        return;
    }
    animal->visibilityPerPlayer[PlayerWindowToRender] = 0;
    PSMTXConcat(CurViewMtx, animal->mtx, *animal->mtxs[PlayerWindowToRender]);
    if (animal->reflectLODmode != 0) {
        PSMTXConcat(WaterReflectionViewMtx, animal->mtx, *animal->reflectionMtxs[PlayerWindowToRender]);
    }
}

void AnimalFollowBuoyPath(s32 idx, f32 arrivalRadius) {
    AnimalStruct* animal = &Animals[idx];
    f32 targetX = animal->targetOffsetMaybe.x + LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x;
    f32 targetZ = animal->targetOffsetMaybe.z + LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z;
    f32 angle = Vec2ToAngleDeg(targetX - animal->position.x, -(targetZ - animal->position.z));
    f32 turnRate;
    f32 fastTurn;
    s32 yawIdx;

    AnimalHeadingDelta = Normalize_Minus180_180(angle - animal->yaw);
    if (AnimalHeadingDelta != 0.0f && angle != 0.0f) {
        turnRate = AnimalDefinitions[animal->type].turnRate;
        if (turnRate <= 1.0f) {
            fastTurn = 1.0f + turnRate;
        } else {
            fastTurn = 2.5f * turnRate;
        }
        if (AnimalHeadingDelta >= turnRate) {
            animal->yaw = Normalize0_360(animal->yaw + turnRate);
            animal->yaw = AnimalHeadingDelta > 45.0f ? Normalize0_360(animal->yaw + fastTurn) : animal->yaw;
        } else if (AnimalHeadingDelta <= -turnRate) {
            animal->yaw = Normalize0_360(animal->yaw - turnRate);
            animal->yaw = AnimalHeadingDelta < -45.0f ? Normalize0_360(animal->yaw - fastTurn) : animal->yaw;
        }
        animal->roll = Normalize_Minus180_180(animal->roll + 0.1f * Normalize_Minus180_180(AnimalHeadingDelta / 3.0f - animal->roll));
        animal->roll = animal->roll > 45.0f ? 45.0f : animal->roll;
        animal->roll = animal->roll < -45.0f ? -45.0f : animal->roll;
    }
    AnimalCurSpeed = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
    animal->pitch = animal->type == YELLOW_HELICOPTER ? AnimalCurSpeed / 7.0f : animal->pitch;
    AnimalMoveSpeed = AnimalCurSpeed + 0.15f * (animal->targetSpeed * ((180.0f - ABS(AnimalHeadingDelta)) / 180.0f) - AnimalCurSpeed);
    if ((animal->position.x - targetX) * (animal->position.x - targetX) + (animal->position.z - targetZ) * (animal->position.z - targetZ) < arrivalRadius * arrivalRadius) {
        if (IsPlayerWithin(animal, animal->triggerRadius)
            && (animal->minLap == 0 || animal->minLap <= RaceContexts[0].currentLap)) {
            if (animal->type == 30 && animal->animChangeStateMaybe != -1) {
                SoundStackPushAtPosition(15000.0f, 8000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x, &animal->velocity.z, 0x91, 1);
            }
            if ((animal->type == ELEPHANT || animal->type == ELEPHANT_ANIMATED) && animal->animChangeStateMaybe != -1 && animal->state == 1) {
                SoundStackPushAtPosition(8000.0f, 3500.0f, &animal->position.x, &animal->position.z, &animal->velocity.x, &animal->velocity.z, 0xAD, 0x488001);
            }
            if (animal->collisionType == 1 && animal->obbList == NULL) {
                RegisterAnimalOBBs(animal);
            } else if (animal->collisionType == 5 && animal->prismList == NULL) {
                RegisterAnimalPrisms(animal);
            }
            yawIdx = (4096 / 360.0f) * animal->yaw;
            animal->velocity.x = AnimalMoveSpeed * SinTable[(yawIdx + 0x400) & 0xFFF];
            animal->velocity.z = AnimalMoveSpeed * SinTable[yawIdx & 0xFFF];
            animal->position.x += animal->velocity.x;
            animal->position.z += animal->velocity.z;
            if (LoadedAnimalBuoys[animal->nextBuoyIdx].animIdx > -1) {
                animal->state = LoadedAnimalBuoys[animal->nextBuoyIdx].animIdx;
                animal->stateTimer = 0;
                animal->animChangeStateMaybe = -1;
            }
            if (LoadedAnimalBuoys[animal->nextBuoyIdx].speed == -2.0f) {
                animal->targetSpeed = AnimalRefPlayerSpeed;
                animal->targetSpeed = animal->targetSpeed < 30.0f ? 30.0f : animal->targetSpeed;
            } else if (LoadedAnimalBuoys[animal->nextBuoyIdx].speed == -3.0f) {
                animal->targetSpeed = 10.0f + AnimalRefPlayerSpeed;
                animal->targetSpeed = animal->targetSpeed < 40.0f ? 40.0f : animal->targetSpeed;
            } else if (LoadedAnimalBuoys[animal->nextBuoyIdx].speed == -4.0f) {
                animal->targetSpeed = 20.0f + AnimalRefPlayerSpeed;
                animal->targetSpeed = animal->targetSpeed < 50.0f ? 50.0f : animal->targetSpeed;
            } else if (LoadedAnimalBuoys[animal->nextBuoyIdx].speed != -1.0f) {
                animal->targetSpeed = LoadedAnimalBuoys[animal->nextBuoyIdx].speed;
            }
            if (LoadedAnimalBuoys[animal->nextBuoyIdx].animIdx == -2) {
                animal->position.x = LoadedAnimalBuoys[animal->nextBuoyIdx].initPosition.x;
                animal->position.z = LoadedAnimalBuoys[animal->nextBuoyIdx].initPosition.z;
            }
            animal->curBuoyIdx = animal->nextBuoyIdx;
            animal->nextBuoyIdx = LoadedAnimalBuoys[animal->curBuoyIdx].nextBuoyIdx;
            animal->triggerRadius = LoadedAnimalBuoys[animal->curBuoyIdx].triggerRadius;
        }
    } else {
        yawIdx = (4096 / 360.0f) * animal->yaw;
        animal->velocity.x = AnimalMoveSpeed * SinTable[(yawIdx + 0x400) & 0xFFF];
        animal->velocity.z = AnimalMoveSpeed * SinTable[yawIdx & 0xFFF];
        animal->position.x += animal->velocity.x;
        animal->position.z += animal->velocity.z;
    }
}

void UpdateDolphinBehavior(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    PAD_STACK(8);

    switch (animal->state) {
    case 0:
    case 2:
        if (animal->animIdx != 1) {
            if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
                animal->animIdx = 1;
                animal->animFrame = 0;
                animal->animChangeStateMaybe = 1;
            } else if (animal->animIdx == 0 && animal->animFrame == 55
                       && (RaceMusicActive != 0 || GameKind_80690fe6 == 4 || GameKind_80690fe6 == 5 || GameKind_80690fe6 == 7)) {
                SoundStackPushAtPosition(6000.0f, 2000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                         &animal->velocity.z, 0x50, 0x41F001);
            }
        }
        if (ABS(animal->position.y - AnimalWaterHeight) > 40.0f) {
            animal->position.y = animal->position.y > AnimalWaterHeight - 20.0f ? animal->position.y - 4.67f : 2.0f + animal->position.y;
        } else {
            animal->position.y = animal->position.y > AnimalWaterHeight - 20.0f ? animal->position.y - 0.67f : 0.67f + animal->position.y;
        }
        break;
    case 1:
        if (animal->animIdx != 0) {
            if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
                animal->animIdx = 0;
                animal->animFrame = 0;
                animal->animChangeStateMaybe = 1;
            }
        } else {
            animal->state = 0;
        }
        if (ABS(animal->position.y - AnimalWaterHeight) > 40.0f) {
            animal->position.y = animal->position.y > AnimalWaterHeight - 20.0f ? animal->position.y - 4.67f : 2.0f + animal->position.y;
        } else {
            animal->position.y = animal->position.y > AnimalWaterHeight - 20.0f ? animal->position.y - 0.67f : 0.67f + animal->position.y;
        }
        break;
    case 3:
        if (animal->animIdx != 3) {
            if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
                animal->animIdx = 3;
                animal->animFrame = 0;
                animal->animChangeStateMaybe = 1;
            }
        } else {
            animal->state = 0;
        }
        break;
    case 4:
        if (animal->animIdx != 2) {
            if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
                animal->animIdx = 2;
                animal->animFrame = 0;
                animal->animChangeStateMaybe = 1;
            }
        } else {
            animal->state = 0;
        }
        break;
    case 6:
        if (ABS(animal->position.y - AnimalWaterHeight) > 40.0f) {
            animal->velY = animal->position.y > AnimalWaterHeight - 20.0f ? animal->velY - 4.67f : 2.0f + animal->velY;
        } else {
            animal->velY = animal->position.y > AnimalWaterHeight - 20.0f ? animal->velY - 0.67f : 0.67f + animal->velY;
        }
        animal->velY = animal->stateTimer < 3 ? animal->velY - 10.0f : animal->velY;
        animal->velY = animal->stateTimer >= 10 && animal->stateTimer <= 15 ? 30.0f + animal->velY : animal->velY;
        animal->velY *= 0.8f;
        animal->pitch = Normalize_Minus180_180(-1.0 * animal->velY);
        animal->pitch = animal->pitch > 90.0f ? 90.0f : animal->pitch;
        animal->pitch = animal->pitch < -90.0f ? -90.0f : animal->pitch;
        animal->position.y += animal->velY;
        animal->stateTimer = (animal->stateTimer + 1) % 65535;
        break;
    }
    if ((animal->animIdx == 2 && animal->animFrame == 58) || (animal->animIdx == 3 && animal->animFrame == 52)) {
        Vec pos;
        Vec params = { 1.0f, 50.0f, 50.0f };

        SoundStackPushAtPosition(6000.0f, 2000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                 &animal->velocity.z, 0x6C + (rand() & 1), 1);
        pos.x = animal->position.x;
        pos.y = CurrentWaterLevel;
        pos.z = animal->position.z;
        PSCreate(PSDescriptorsByType[5], &pos, &params);
    } else if ((animal->animIdx == 2 && animal->animFrame == 32) || (animal->animIdx == 3 && animal->animFrame == 28)) {
        Vec pos;
        Vec params = { 1.0f, 40.0f, 40.0f };

        SoundStackPushAtPosition(6000.0f, 2000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                 &animal->velocity.z, 0x6C + (rand() & 1), 1);
        pos.x = animal->position.x;
        pos.y = CurrentWaterLevel;
        pos.z = animal->position.z;
        PSCreate(PSDescriptorsByType[5], &pos, &params);
    }
}

void UpdatePenguinAnimFromState(s32 idx) {
    AnimalStruct* animal = &Animals[idx];

    switch (animal->state) {
    case 2:
        if (animal->animIdx != 0 &&
            animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            animal->animIdx = 0;
            animal->animFrame = 0;
            animal->animChangeStateMaybe = 1;
        }
        break;
    case 0:
        if (animal->animIdx != 0 &&
            animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            animal->animIdx = 0;
            animal->animFrame = 0;
            animal->animChangeStateMaybe = 1;
        }
        break;
    case 1:
        if (animal->animIdx != 1 &&
            animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            animal->animIdx = 1;
            animal->animFrame = 0;
            animal->animChangeStateMaybe = 1;
        }
        break;
    case 3:
        if (animal->animIdx != 2 &&
            animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            animal->animIdx = 2;
            animal->animFrame = 0;
            animal->animChangeStateMaybe = 1;
        }
        break;
    case 4:
        if (animal->animIdx != 3 &&
            animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            animal->animIdx = 3;
            animal->animFrame = 0;
            animal->animChangeStateMaybe = 1;
        }
        break;
    }
}

void UpdateYellowHeliAltitude(s32 idx) {
    AnimalStruct* animal = &Animals[idx];

    switch (animal->state) {
    case 0:
        if (ABS(animal->position.y - 600.0f) > 30.0f) {
            animal->velY = animal->position.y > 600.0f ? animal->velY - 3.33f : animal->velY + 3.33f;
        } else {
            animal->velY = animal->position.y > 600.0f ? animal->velY - 0.67f : animal->velY + 0.67f;
        }
        animal->velY *= 0.86f;
        animal->position.y += animal->velY;
        break;
    case 1:
        if (ABS(animal->position.y - 200.0f) > 30.0f) {
            animal->velY = animal->position.y > 200.0f ? animal->velY - 3.33f : animal->velY + 3.33f;
        } else {
            animal->velY = animal->position.y > 200.0f ? animal->velY - 0.67f : animal->velY + 0.67f;
        }
        animal->velY *= 0.86f;
        animal->position.y += animal->velY;
        break;
    }
}

void UpdateOrcaBehavior(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    PAD_STACK(8);

    switch (animal->state) {
    case 2:
    case 5:
        if (animal->animIdx != 2 &&
            animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            animal->animIdx = 2;
            animal->animFrame = 0;
            animal->animChangeStateMaybe = 1;
        }
        break;
    case 1:
    case 4:
        if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            if (animal->animIdx != 0) {
                animal->animIdx = 0;
                animal->animFrame = 0;
                animal->animChangeStateMaybe = 1;
            } else {
                animal->animIdx = 2;
                animal->animFrame = 0;
                animal->state = 2;
            }
        }
        break;
    case 6:
        if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1 &&
            RaceContexts[AnimalRefPlayerIdx].currentLap == 3) {
            if (animal->animIdx != 1) {
                animal->animIdx = 1;
                animal->animFrame = 0;
                animal->animChangeStateMaybe = 1;
            } else {
                animal->animIdx = 2;
                animal->animFrame = 0;
                animal->state = 2;
            }
        }
        break;
    case 0:
    case 3:
        if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            if (animal->animIdx != 1) {
                animal->animIdx = 1;
                animal->animFrame = 0;
                animal->animChangeStateMaybe = 1;
            } else {
                animal->animIdx = 2;
                animal->animFrame = 0;
                animal->state = 2;
            }
        }
        break;
    }
    if ((animal->animIdx == 0 && animal->animFrame == animal->splashFrame) || (animal->animIdx == 1 && animal->animFrame == 37)) {
        Vec pos;
        Vec params = { 1.0f, 225.0f, 225.0f };

        if (RaceMusicActive != 0 || GameKind_80690fe6 == 4 || GameKind_80690fe6 == 5 || GameKind_80690fe6 == 7) {
            SoundStackPushAtPosition(6000.0f, 2000.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0x94, 0x109);
        }
        pos.x = animal->position.x;
        pos.y = CurrentWaterLevel;
        pos.z = animal->position.z;
        PSCreate(PSDescriptorsByType[5], &pos, &params);
        CreateWake(animal->position.x, animal->position.z, 190, 15, 600, 15, 1200);
    }
}

f32 Normalize_Minus180_180(f32 angle) {
    while (angle > 180.0f) {
        angle -= 360.0f;
    }
    while (angle < -180.0f) {
        angle += 360.0f;
    }
    return angle;
}

f32 Normalize0_360(f32 angle) {
    while (angle >= 360.0f) {
        angle -= 360.0f;
    }
    while (angle < 0.0f) {
        angle += 360.0f;
    }
    return angle;
}

// The angle of (x, z) in whole degrees, from acos in each quadrant
f32 Vec2ToAngleDeg(f32 x, f32 z) {
    f32 lenSq;
    f32 invLen;
    f32 angle;

    if ((lenSq = x * x + z * z) != 0.0f) {
        invLen = 1.0f / sqrtf(lenSq);
    } else {
        return 0.0f;
    }
    x *= invLen;
    z *= invLen;
    if (x >= 0.0f) {
        if (z >= 0.0f) {
            if (x < z) {
                angle = (s32)acos(x);
            } else {
                angle = 90 - (s32)acos(z);
            }
        } else {
            z = -z;
            if (x < z) {
                angle = 360 - (s32)acos(x);
            } else {
                angle = (s32)acos(z) + 270;
            }
        }
    } else {
        x = -x;
        if (z >= 0.0f) {
            if (x < z) {
                angle = 180 - (s32)acos(x);
            } else {
                angle = (s32)acos(z) + 90;
            }
        } else {
            z = -z;
            if (x < z) {
                angle = (s32)acos(x) + 180;
            } else {
                angle = 270 - (s32)acos(z);
            }
        }
    }
    return 360.0f - angle;
}

// TRUE when the point p is strictly inside the circle of center (cx, cz) and radius r on the XZ plane
#define IN_CIRCLE(p, cx, cz, r) (((p).x - (cx)) * ((p).x - (cx)) + ((p).z - (cz)) * ((p).z - (cz)) < (r) * (r))

// TRUE when the tutorial dolphin is in one of the circles where it may not go
BOOL IsTutDolphinInBlockedArea(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    BOOL blocked;

    blocked = IN_CIRCLE(animal->position, 112.0f, 5108.0f, 1100.0f) || IN_CIRCLE(animal->position, 3252.0f, 3922.0f, 1200.0f)
        || IN_CIRCLE(animal->position, -3520.0f, -85.0f, 1770.0f) || IN_CIRCLE(animal->position, 179.0f, -2485.0f, 1400.0f)
        || IN_CIRCLE(animal->position, 3063.0f, -1319.0f, 2200.0f) || IN_CIRCLE(animal->position, 1425.0f, 3603.0f, 1000.0f)
        || IN_CIRCLE(animal->position, 1159.0f, 4182.0f, 1000.0f) || IN_CIRCLE(animal->position, 2441.0f, -5018.0f, 1000.0f)
        || IN_CIRCLE(animal->position, 32.0f, -4958.0f, 1000.0f) || IN_CIRCLE(animal->position, -2511.0f, -4971.0f, 1000.0f);
    if (blocked) {
        return TRUE;
    }
    return FALSE;
}

// Builds the matrix from the scale, the angles in degrees and the position
void UpdateAnimalMtx(AnimalStruct* animal) {
    f32 scale = animal->scale;
    f32 pitch = Normalize0_360(animal->pitch);
    f32 yaw = Normalize0_360(90.0f - animal->yaw);
    f32 roll = Normalize0_360(animal->roll);
    s32 pitchIdx = (4096 / 360.0f) * pitch;
    s32 yawIdx = (4096 / 360.0f) * yaw;
    s32 rollIdx = (4096 / 360.0f) * roll;
    f32 sinPitch = SinTable[pitchIdx & 0xFFF];
    f32 sinYaw = SinTable[yawIdx & 0xFFF];
    f32 sinRoll = SinTable[rollIdx & 0xFFF];
    f32 cosPitch = SinTable[(pitchIdx + 0x400) & 0xFFF];
    f32 cosYaw = SinTable[(yawIdx + 0x400) & 0xFFF];
    f32 cosRoll = SinTable[(rollIdx + 0x400) & 0xFFF];
    f32 sinYawSinRoll, sinYawCosRoll, sinRollCosYaw, cosYawCosRoll;

    animal->mtx[1][2] = scale * -sinPitch;
    animal->mtx[0][2] = scale * (sinYaw * cosPitch);
    animal->mtx[2][2] = scale * (cosPitch * cosYaw);
    animal->mtx[1][0] = scale * (cosPitch * sinRoll);
    animal->mtx[1][1] = scale * (cosPitch * cosRoll);
    sinYawSinRoll = sinYaw * sinRoll;
    sinYawCosRoll = sinYaw * cosRoll;
    sinRollCosYaw = sinRoll * cosYaw;
    cosYawCosRoll = cosYaw * cosRoll;
    animal->mtx[0][0] = scale * (cosYawCosRoll + sinPitch * sinYawSinRoll);
    animal->mtx[0][1] = scale * (sinPitch * sinYawCosRoll - sinRollCosYaw);
    animal->mtx[2][0] = scale * (sinPitch * sinRollCosYaw - sinYawCosRoll);
    animal->mtx[2][1] = scale * (sinYawSinRoll + sinPitch * cosYawCosRoll);
    animal->mtx[0][3] = animal->position.x;
    animal->mtx[1][3] = animal->position.y;
    animal->mtx[2][3] = animal->position.z;
}

void UpdateAnimalLookAt(AnimalStruct* animal) {
    MTXLookAt2(animal->mtx, animal->forwardMaybe.x, animal->forwardMaybe.y, animal->forwardMaybe.z, animal->upMaybe.x,
               animal->upMaybe.y, animal->upMaybe.z, animal->position.x, animal->position.y, animal->position.z);
}

void UpdateAnimalOBBs(AnimalStruct* animal) {
    s16 i;
    WorldOBB* dst;
    WorldOBB* src;

    if (animal->obbList != NULL) {
        dst = &AnimalOBBs[animal->obbOutIdx];
        src = animal->obbList;
        for (i = 0; i < animal->numOBBs; i++) {
            PSMTXMultVec(animal->mtx, &src->corner, &dst->corner);
            MTXMultVecSR(animal->mtx, &src->axes[0], &dst->axes[0]);
            MTXMultVecSR(animal->mtx, &src->axes[1], &dst->axes[1]);
            MTXMultVecSR(animal->mtx, &src->axes[2], &dst->axes[2]);
            dst++;
            src++;
        }
    }
}

void UpdateAnimalPrisms(AnimalStruct* animal) {
    AnimalPrism* dst;
    AnimalPrism* src;
    s16 i;

    if (animal->prismList != NULL) {
        dst = &AnimalPrisms[animal->prismOutIdx];
        src = animal->prismList;
        for (i = 0; i < animal->numPrisms; i++) {
            PSMTXMultVec(animal->mtx, &src->point, &dst->point);
            MTXMultVecSR(animal->mtx, &src->normal, &dst->normal);
            MTXMultVecSR(animal->mtx, &src->edge1, &dst->edge1);
            MTXMultVecSR(animal->mtx, &src->edge2, &dst->edge2);
            MTXMultVecSR(animal->mtx, &src->edge3, &dst->edge3);
            dst++;
            src++;
        }
    }
}

void UpdateBirdAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];
    f32 savedSpeed;
    f32 speed;
    f32 playerDistSq;
    f32 targetX;
    f32 targetY;
    f32 targetZ;
    f32 triggerRadiusSq;
    AnimalBuoy* buoy;
    f32 distSq;
    f32 delta;
    f32 maxSpeed;
    f32 dy;
    s32 yawIdx;
    s16 i;
    PAD_STACK(0x20);

    targetX = animal->targetOffsetMaybe.x + LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x;
    targetY = animal->targetOffsetMaybe.y + LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.y;
    targetZ = animal->targetOffsetMaybe.z + LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z;
    speed = sqrtf(animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z);
    triggerRadiusSq = animal->triggerRadius * animal->triggerRadius;
    playerDistSq = (AnimalRefPlayerPosX - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) * (AnimalRefPlayerPosX - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) +
                   (AnimalRefPlayerPosZ - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z) * (AnimalRefPlayerPosZ - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z);

    if (GameKind_80690fe6 == 3) {
        for (i = 1; i < NumHumanPlayers; i++) {
            distSq = (JetSkis[i].position.x - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) * (JetSkis[i].position.x - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) +
                     (JetSkis[i].position.z - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z) * (JetSkis[i].position.z - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z);
            playerDistSq = distSq < playerDistSq ? distSq : playerDistSq;
        }
    } else if (animal->visibilityPerPlayer[0] == 0) {
        for (i = 1; i < NumCharactersInRace; i++) {
            distSq = (JetSkis[i].position.x - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) * (JetSkis[i].position.x - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x) +
                     (JetSkis[i].position.z - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z) * (JetSkis[i].position.z - LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.z);
            playerDistSq = distSq < playerDistSq ? distSq : playerDistSq;
        }
    }
    switch (animal->floatMode) {
    case 2:
        delta = Normalize_Minus180_180(Vec2ToAngleDeg(targetX - animal->position.x, -(targetZ - animal->position.z)) - animal->yaw);
        if (ABS(delta) > 170.0f) {
            delta = idx % 2 == 0 ? 170.0f : -170.0f;
        }
        if (delta > 0.0f) {
            animal->yaw += 2.0f;
            animal->yaw = delta > 45.0f ? animal->yaw + 3.0f : animal->yaw;
        } else {
            animal->yaw -= 2.0f;
            animal->yaw = delta < -45.0f ? animal->yaw - 3.0f : animal->yaw;
        }
        maxSpeed = 30.0f * ((180.0f - ABS(delta)) / 180.0f);
        animal->roll = Normalize_Minus180_180(animal->roll + 0.1 * Normalize_Minus180_180(delta - animal->roll));
        animal->roll = animal->roll > 45.0f ? 45.0f : animal->roll;
        animal->roll = animal->roll < -45.0f ? -45.0f : animal->roll;
        speed += 0.1f * (maxSpeed - speed);
        yawIdx = (4096 / 360.0f) * animal->yaw;
        animal->velocity.x = speed * SinTable[(yawIdx + 0x400) & 0xFFF];
        animal->velocity.z = speed * SinTable[yawIdx & 0xFFF];
        animal->position.x += animal->velocity.x;
        animal->position.z += animal->velocity.z;
        if (sqrtf((targetX - animal->position.x) * (targetX - animal->position.x) + (targetZ - animal->position.z) * (targetZ - animal->position.z)) <
                animal->animChangeStateMaybe ||
            --animal->field30_0xa6 <= 0) {
            animal->floatMode = 7;
            animal->field30_0xa6 = 0;
            animal->field31_0xa8 = (anotherRand() & 0xF) + 10;
        }
        if (playerDistSq < triggerRadiusSq) {
            // TODO: the next buoy is the current one, so the bird stays at this buoy
            animal->curBuoyIdx = animal->nextBuoyIdx;
            animal->nextBuoyIdx = animal->curBuoyIdx;
            animal->targetSpeed = LoadedAnimalBuoys[animal->curBuoyIdx].speed;
            animal->triggerRadius = 12000.0f;
            animal->state = LoadedAnimalBuoys[animal->curBuoyIdx].animIdx;
            animal->floatMode = 3;
            animal->field31_0xa8 = 0;
            animal->field30_0xa6 = 0;
        }
        if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
            animal->animFrame = 0;
        }
        break;
    case 7:
        if (speed < animal->targetSpeed) {
            yawIdx = (4096 / 360.0f) * animal->yaw;
            animal->velocity.x += 2.0f * SinTable[(yawIdx + 0x400) & 0xFFF];
            animal->velocity.z += 2.0f * SinTable[yawIdx & 0xFFF];
        }
        animal->position.x += animal->velocity.x;
        animal->position.z += animal->velocity.z;
        if (ABS(animal->position.y - targetY) > 10.0f) {
            if (animal->type == PIGEON) {
                dy = targetY - animal->position.y;
                buoy = &LoadedAnimalBuoys[animal->curBuoyIdx];
                distSq = sqrtf((animal->position.x - buoy->initPosition.x) * (animal->position.x - buoy->initPosition.x) +
                               (animal->position.z - buoy->initPosition.z) * (animal->position.z - buoy->initPosition.z));
                animal->position.y += distSq ? dy * (animal->targetSpeed / distSq) : 0.05f * dy;
            } else {
                dy = targetY - animal->position.y;
                animal->position.y += 0.05f * dy;
            }
        }
        animal->field30_0xa6++;
        if (animal->field30_0xa6 >= animal->field31_0xa8) {
            animal->field30_0xa6 = anotherRand() & 40;
            animal->field32_0xaa = 0;
            animal->field31_0xa8 = 0;
            animal->floatMode = animal->state;
            if (animal->state == 2) {
                animal->targetOffsetMaybe.y = 20.0f + (anotherRand() & 0x7FU);
            } else {
                animal->targetOffsetMaybe.y = 0.0f;
            }
        }
        if (playerDistSq < triggerRadiusSq && animal->triggerRadius != 12000.0f) {
            animal->curBuoyIdx = animal->nextBuoyIdx;
            animal->nextBuoyIdx = animal->curBuoyIdx;
            animal->targetSpeed = LoadedAnimalBuoys[animal->curBuoyIdx].speed;
            animal->triggerRadius = 12000.0f;
            animal->state = LoadedAnimalBuoys[animal->curBuoyIdx].animIdx;
            animal->floatMode = 3;
            animal->field31_0xa8 = 0;
            animal->field30_0xa6 = 0;
        }
        break;
    case 0:
    case 1:
        animal->position.x = targetX;
        animal->position.y = animal->floatMode == 1 ? AnimalWaterHeight : targetY;
        animal->position.z = targetZ;
        animal->roll = 0.0f;
        if (playerDistSq >= triggerRadiusSq) {
            break;
        }
        animal->pitch = 0.0f;
        animal->floatMode = 5;
        if (animal->type == PIGEON && (RaceMusicActive != 0 || GameKind_80690fe6 == 4 || GameKind_80690fe6 == 5 || GameKind_80690fe6 == 7)) {
            SoundStackPushAtPosition(3000.0f, 700.0f, &animal->position.x, &animal->position.z, &animal->velocity.x,
                                     &animal->velocity.z, 0xBE, 0x11);
        }
        animal->animFrame = 0;
        animal->animIdx = animal->type == DUCK ? 0 : 1;
        animal->animIdx = animal->type == PIGEON ? 0 : animal->animIdx;
        animal->field31_0xa8 = 0;
        animal->field30_0xa6 = 0;
        animal->yaw = Normalize_Minus180_180(Vec2ToAngleDeg(animal->position.x - AnimalRefPlayerPosX, -(animal->position.z - AnimalRefPlayerPosZ)) +
                                             ((anotherRand() & 0xFF) - 128));
        animal->velocity.x = animal->velocity.z = 0.0f;
        animal->velocity.y = (anotherRand() & (s32)(animal->targetSpeed - 1.0f)) + 1U;
        animal->field32_0xaa = (anotherRand() & 0xF) + 4;
        animal->curBuoyIdx = animal->nextBuoyIdx;
        animal->nextBuoyIdx = animal->curBuoyIdx;
        animal->targetSpeed = LoadedAnimalBuoys[animal->curBuoyIdx].speed;
        animal->triggerRadius = LoadedAnimalBuoys[animal->curBuoyIdx].triggerRadius;
        if (LoadedAnimalBuoys[animal->curBuoyIdx].animIdx == 0 || LoadedAnimalBuoys[animal->curBuoyIdx].animIdx == 1) {
            animal->targetOffsetMaybe.y = 250.0f;
            animal->velocity.y = 40.0f;
        }
        animal->state = LoadedAnimalBuoys[animal->curBuoyIdx].animIdx;
        break;
    case 5:
        if (animal->field32_0xaa <= 0) {
            animal->field32_0xaa--;
        } else {
            animal->field30_0xa6++;
            animal->animFrame += 3;
            if (animal->animFrame >= AnimalDefinitions[animal->type].anims[animal->animIdx]->tracks[0]->numFrames - 1) {
                animal->animFrame = 0;
            }
            if (animal->field30_0xa6 >= 10) {
                animal->floatMode = 3;
                animal->triggerRadius = 12000.0f;
                animal->field32_0xaa = 0;
                animal->field30_0xa6 = 0;
                animal->field31_0xa8 = (anotherRand() & 0x17) + 15;
            }
        }
        break;
    case 3:
        savedSpeed = animal->targetSpeed;
        AnimalFollowBuoyPath(idx, animal->animChangeStateMaybe);
        if (ABS(animal->position.y - targetY) > 10.0f) {
            if (animal->type == PIGEON) {
                dy = targetY - animal->position.y;
                buoy = &LoadedAnimalBuoys[animal->curBuoyIdx];
                distSq = sqrtf((animal->position.x - buoy->initPosition.x) * (animal->position.x - buoy->initPosition.x) +
                               (animal->position.z - buoy->initPosition.z) * (animal->position.z - buoy->initPosition.z));
                animal->position.y += distSq ? dy * (animal->targetSpeed / distSq) : 0.05f * dy;
            } else {
                dy = targetY - animal->position.y;
                animal->position.y += 0.05f * dy;
            }
        }
        if (animal->animChangeStateMaybe < 0) {
            animal->floatMode = animal->state;
            animal->animChangeStateMaybe = 200.0f + 10.0f * (anotherRand() & 0xFU);
            switch (animal->floatMode) {
            case 0:
            case 1:
                animal->floatMode = 6;
                animal->targetOffsetMaybe.x = (anotherRand() & 0x1FF) - 256;
                animal->targetOffsetMaybe.z = (anotherRand() & 0xFF) - 128;
                animal->nextBuoyIdx = animal->curBuoyIdx;
                animal->targetSpeed = savedSpeed;
                animal->targetOffsetMaybe.y = 0.0f;
                animal->triggerRadius = 12000.0f;
                break;
            case 3:
                animal->targetOffsetMaybe.x = 0.0f;
                animal->targetOffsetMaybe.y = 20.0f + (anotherRand() & 0x7FU);
                animal->targetOffsetMaybe.z = 0.0f;
                animal->field30_0xa6 = 0;
                animal->field32_0xaa = 0;
                animal->field31_0xa8 = 0;
                break;
            case 2:
                animal->targetOffsetMaybe.x = 0.0f;
                animal->targetOffsetMaybe.y = 20.0f + (anotherRand() & 0x7FU);
                animal->targetOffsetMaybe.z = 0.0f;
                animal->field30_0xa6 = anotherRand() & 40;
                animal->field32_0xaa = 0;
                animal->field31_0xa8 = 0;
                break;
            }
        }
        break;
    case 6:
        savedSpeed = animal->targetSpeed;
        if (animal->animChangeStateMaybe > 0) {
            AnimalFollowBuoyPath(idx, animal->animChangeStateMaybe);
        }
        if (animal->animChangeStateMaybe < 0) {
            if (playerDistSq < LoadedAnimalBuoys[animal->curBuoyIdx].triggerRadius * LoadedAnimalBuoys[animal->curBuoyIdx].triggerRadius) {
                animal->floatMode = 7;
                animal->field30_0xa6 = 0;
                animal->field31_0xa8 = (anotherRand() & 0xF) + 10;
                animal->nextBuoyIdx = animal->curBuoyIdx;
                animal->triggerRadius = 12000.0f;
                animal->targetOffsetMaybe.y = 200.0f;
                animal->animChangeStateMaybe = 200.0f + 10.0f * (anotherRand() & 0xFU);
                animal->targetSpeed = savedSpeed;
                animal->state = 6;
            }
            if (ABS(animal->position.y - targetY) > 5.0f) {
                if (animal->type == PIGEON) {
                    dy = targetY - animal->position.y;
                    buoy = &LoadedAnimalBuoys[animal->curBuoyIdx];
                    distSq = sqrtf((animal->position.x - buoy->initPosition.x) * (animal->position.x - buoy->initPosition.x) +
                                   (animal->position.z - buoy->initPosition.z) * (animal->position.z - buoy->initPosition.z));
                    animal->position.y += distSq ? dy * (animal->targetSpeed / distSq) : 0.05f * dy;
                } else {
                    dy = targetY - animal->position.y;
                    animal->position.y += 0.05f * dy;
                }
            } else {
                animal->floatMode = animal->state;
                animal->animChangeStateMaybe = 200.0f + 10.0f * (anotherRand() & 0xFU);
                animal->type = LoadedAnimalBuoys[animal->curBuoyIdx].type;
            }
        }
        break;
    }
}
