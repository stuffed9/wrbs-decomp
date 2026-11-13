#include "types.h"
#include "placeholder.h"
#include <dolphin.h>
#include <libc/math.h>
#include <string.h>
#include <wr/animal.h>
#include <wr/coursecollision.h>
#include <wr/editMesh.h>
#include <wr/coursefiles.h>
#include <wr/filecontents.h>
#include <wr/gamestate.h>
#include <wr/jetski.h>
#include <wr/mathUnk_80099F88.h>
#include <wr/quickview.h>
#include <wr/qvstruct.h>
#include <wr/rideranim.h>
#include <wr/scene.h>
#include <wr/wrAnimal.h>
#include <wr/wrCourseCull.h>
#include <wr/wrEffects.h>
#include <wr/wrMain.h>
#include <wr/wrSpatialSound.h>

#define MAX_ANIMAL_TYPES 80
#define MAX_ANIMALS 75
#define MAX_ANIMAL_OBBS 75
#define MAX_ANIMAL_PRISMS 128

#define ABS(x) ((x) >= 0 ? (x) : -(x))

extern volatile OSHeapHandle __OSCurrHeap;

extern Mtx CurViewMtx;
extern Mtx lbl_8039E134; // the view matrix of reflections
extern s16 PlayerWindowToRender;
extern GXColor WhiteColor;
extern u32 GXPosMtxIds[];
extern QvStruct* CurQvStruct;
extern TEXPalettePtr CurTexPalette;
extern Scene* CurScenePtr;
extern f32 SinTable[4096];

extern AnimalDefinition AnimalDefinitionArray[MAX_ANIMAL_TYPES];
extern AnimalDefinition* AnimalDefinitions;
extern s16 AnimalTypes;
extern s16 NumAnimals;
extern Scene* ScenePointer;
extern GeomStruct* ObjectPointer;
extern u32 lbl_80691418; // the size of Animal/Animals.all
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
extern AnimalBuoy* CourseAnimalBuoyLists[][22]; // TODO: [21] is the list of REWARD_STATE, the rest by weather?
extern AnimalBuoy* LoadedAnimalBuoys;
extern s16 NumLoadedAnimalBuoys;
extern s16 NumTutDolphinAnimals;
extern s16 NumHumanPlayers;
extern void* lbl_8069138C;
extern s32 lbl_806913DC;
extern s32 lbl_806913E0; // the number of tutorial dolphins that follow the leader
extern s16 lbl_806913E4; // the number of orcas that follow each leader
extern CourseFiles lbl_802C9FC4[10][21];
extern s16 CurrentWaterLevel;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);

// .bss: the statics come first, then the globals by first use
static u8 AnimalTypeCounts[MAX_ANIMAL_TYPES + 1]; // the last one counts the unknown types
static u8 lbl_805A4EC4[0xCC]; // TODO: fabricated, fills the gap up to Animals (0x120)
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
void UpdatePenguinAnimFromState(s32 idx);
void UpdateYellowHeliAltitude(s32 idx);
void UpdateObjectAnimal(s32 idx);
f32 Vec2ToAngleDeg(f32 x, f32 z);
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
        case SHARK:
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

    lbl_806913DC = 0;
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
            animal->type = lbl_806913E0 >= i + 1 ? TUT_DOLPHIN : animal->type;
            for (j = 0; j < 4; j++) {
                animal->visibilityPerPlayer[j] = lbl_806913E0 >= i + 1 ? 0 : -1;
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
        for (i = 0; i < lbl_806913E4; i++) {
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
        if (lbl_802C9FC4[CourseId][WeatherIndex].weatherType == 4) {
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
// written the same way, matches).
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
        if (lbl_802C9FC4[CourseId][WeatherIndex].weatherType == 4) {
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
            end = lbl_80691418;
        } else {
            end = header[i + 2];
        }
        AnimalsAllEntryTable[i].length = OSRoundUp32B(end - start);
        AnimalsAllEntryTable[i].addr = (void*)start;
    }
}

// Animal files: a count, then offsets to the geometry, the texture palette and each animation
// TODO: the original skips with `bge L; b next` for each of the four tests (numEntries >= 2, numEntries >= 3,
// numAnims > 0, numAnims == numEntries - 2), its frame is 0x10 bigger, and j is compared as an s32 but passed
// as an s16. Tried continue, empty if/else, nested ifs and a static inline helper with returns.
void InitAnimalsFromMemInfo(void) {
    AnimalDefinition* def;
    u32* header;
    s32 numEntries;
    s16 i;
    s32 j;
    u32 sceneOffset;
    u32 paletteOffset;

    if (KeepCourseDataLoadedMaybe != 1) {
        FreeAnimalAnimTables();
        for (i = 0; i < AnimalTypes; i++) {
            if (AnimalTypeCounts[i] != 0) {
                header = AnimalFileContents[i].addr;
                numEntries = *header;
                def = &AnimalDefinitions[i];
                if (numEntries >= 2) {
                    sceneOffset = *++header;
                    paletteOffset = *++header;
                    AnimalQvStructArray[i].scenePtr = (Scene*)((u8*)AnimalFileContents[i].addr + sceneOffset);
                    AnimalQvStructArray[i].sceneSizeBytes = paletteOffset - sceneOffset;
                    AnimalQvStructArray[i].texPalette =
                        (TEXPalettePtr)((u8*)AnimalFileContents[i].addr + paletteOffset);
                    UnpackTexPalette(AnimalQvStructArray[i].texPalette);
                    if (QvInitDynamicNODVDLOAD(&AnimalQvStructArray[i]) < 0) {
                        OSPanic("wrAnimal.c", 2249, "InitAnimalsFromMemInfo: error loading Animal Geometry\n");
                    }
                    VerifyQuickViewScene(&AnimalQvStructArray[i]);
                    if (numEntries >= 3 && def->numAnims > 0 && def->numAnims == numEntries - 2) {
                        def->anims = OSAllocFromHeap(__OSCurrHeap, def->numAnims * sizeof(AnimData*));
                        for (j = 0; j < def->numAnims; j++) {
                            LoadAnimalAnimation(def, j, (u8*)AnimalFileContents[i].addr + *++header);
                        }
                    }
                }
            }
        }
    }
}

// TODO: registers only: the original keeps total in r0 and the buoy in r3 (ours r6 and r5).
// total is dead, maybe it was printed in the empty loop at the end.
void CountCourseAnimalBuoys(void) {
    AnimalBuoy* buoy;
    s16 i;
    s32 total;

    if (NextGameState == REWARD_STATE) {
        LoadedAnimalBuoys = CourseAnimalBuoyLists[CourseId][21];
    } else {
        LoadedAnimalBuoys = CourseAnimalBuoyLists[CourseId][WeatherIndex];
    }
    NumLoadedAnimalBuoys = 0;
    memset(AnimalTypeCounts, 0, sizeof(AnimalTypeCounts));
    total = 0;
    for (buoy = LoadedAnimalBuoys; buoy->type != -1 && buoy->nextBuoyIdx != -1; buoy++) {
        if (buoy->type < AnimalTypes && buoy->type < MAX_ANIMAL_TYPES) {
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
            } else if (AnimalDefinitions[buoy->type].numMtxs_0xa != 0) {
                AnimalTypeCounts[buoy->type] += buoy->count;
            }
            total += buoy->count;
        } else {
            AnimalTypeCounts[MAX_ANIMAL_TYPES]++;
        }
        NumLoadedAnimalBuoys++;
    }
    if (GameKind_80690fe6 == 1) {
        AnimalTypeCounts[72]++;
    }
    if (GameKind_80690fe6 == 4) {
        AnimalTypeCounts[1]++;
    }
    for (i = 0; i < AnimalTypes; i++) {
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
// TODO: registers only: the original has i in r3 and anims in r8, ours the reverse.
void LoadAnimalAnimation(AnimalDefinition* def, s16 animIdx, u8* file) {
    u8* data = file + 8;
    u16 numTracks = *(u16*)(file + 4);
    u16 numFrames = *(u16*)(file + 6);
    AnimData** anims = def->anims;
    s32 tracksOffset = numTracks * sizeof(AnimTrack*) + sizeof(AnimData);
    s32 framesOffset = tracksOffset + numTracks * sizeof(AnimTrack);
    AnimTrack* track;
    s32 i;
    AnimData** slot;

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

// TODO: waits for .data: the original reaches the strings from the pool base lbl_8025FD60 (addis; subi)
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
    if (lbl_8069138C != NULL) {
        OSFreeToHeap(__OSCurrHeap, lbl_8069138C);
        lbl_8069138C = NULL;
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

// TODO: registers only: start and numBatches - 1 are swapped (r31/r30), and the inner loop counters
// use other registers (the original has a different one in each of the four loops).
void DrawAnimal(s16 idx) {
    AnimalStruct* animal = &Animals[idx];
    s16 start;
    s16 numBatches;
    s16 numParts = animal->numParts;
    Mtx* mtxs = animal->mtxs[PlayerWindowToRender];
    s16 i;
    s16 remainder;
    s16 count;
    s16 quot;
    s16 j;

    CurQvStruct = &AnimalQvStructArray[animal->type];
    ScenePointer = CurQvStruct->scenePtr;
    CurTexPalette = CurQvStruct->texPalette;
    CurScenePtr = CurQvStruct->scenePtr;
    if (numParts > 10) {
        quot = numParts / 10;
        remainder = numParts % 10;
        numBatches = remainder != 0 ? quot + 1 : quot;
        count = 10;
        start = 0;
        for (i = 0; i < numBatches; i++) {
            if (i == numBatches - 1) {
                count = remainder;
            }
            for (j = 0; j < count; j++) {
                GXLoadPosMtxImm(mtxs[start + j], GXPosMtxIds[j]);
            }
            for (j = 0; j < count; j++) {
                ObjectPointer = (GeomStruct*)ScenePointer->objectPtrArray[start + j];
                DrawAnimalPart(ObjectPointer);
            }
            start += 10;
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

void UpdateDolphinAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];

    AnimalFollowBuoyPath(idx, AnimalDefinitions[animal->type].arrivalRadius);
    UpdateDolphinBehavior(idx);
    if (animal->animIdx == 1) {
        SpawnAnimalSplashParticle(animal);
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

void UpdatePenguinAnimal(s32 idx) {
    AnimalStruct* animal = &Animals[idx];

    if (animal->floatMode == 0) {
        AnimalFollowBuoyPath(idx, AnimalDefinitions[animal->type].arrivalRadius);
        UpdateAnimalBuoyancy(animal);
        UpdatePenguinAnimFromState(idx);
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
        PSMTXConcat(lbl_8039E134, animal->mtx, *animal->reflectionMtxs[PlayerWindowToRender]);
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
// TODO: float registers only: ours copies lenSq to f6 for the inline sqrtf (fmr), the original computes it there.
f32 Vec2ToAngleDeg(f32 x, f32 z) {
    f32 lenSq = x * x + z * z;
    f32 invLen;
    f32 angle;

    if (lenSq != 0.0f) {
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

// Builds the matrix from the scale, the angles in degrees and the position
// TODO: float registers only (sinPitch is f7 in the original, f11 here), and one lfs scheduled later.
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

    animal->mtx[1][2] = scale * -sinPitch;
    animal->mtx[0][2] = scale * (sinYaw * cosPitch);
    animal->mtx[2][2] = scale * (cosPitch * cosYaw);
    animal->mtx[1][0] = scale * (cosPitch * sinRoll);
    animal->mtx[1][1] = scale * (cosPitch * cosRoll);
    animal->mtx[0][0] = scale * (cosYaw * cosRoll + sinPitch * (sinYaw * sinRoll));
    animal->mtx[0][1] = scale * (sinPitch * (sinYaw * cosRoll) - sinRoll * cosYaw);
    animal->mtx[2][0] = scale * (sinPitch * (sinRoll * cosYaw) - sinYaw * cosRoll);
    animal->mtx[2][1] = scale * (sinYaw * sinRoll + sinPitch * (cosYaw * cosRoll));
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
