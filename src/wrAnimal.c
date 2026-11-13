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

extern volatile OSHeapHandle __OSCurrHeap;

extern Mtx CurViewMtx;
extern Mtx lbl_8039E134; // the view matrix of reflections
extern s16 PlayerWindowToRender;
extern GXColor WhiteColor;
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
extern s16 NumHumanPlayers;
extern void* lbl_8069138C;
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
