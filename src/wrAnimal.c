#include "types.h"
#include "placeholder.h"
#include <dolphin.h>
#include <string.h>
#include <wr/animal.h>
#include <wr/coursecollision.h>
#include <wr/editMesh.h>
#include <wr/filecontents.h>
#include <wr/mathUnk_80099F88.h>
#include <wr/quickview.h>
#include <wr/qvstruct.h>
#include <wr/rideranim.h>
#include <wr/scene.h>
#include <wr/wrAnimal.h>
#include <wr/wrCourseCull.h>
#include <wr/wrEffects.h>

#define MAX_ANIMAL_TYPES 80

extern volatile OSHeapHandle __OSCurrHeap;

extern Mtx CurViewMtx;
extern Mtx lbl_8039E134; // the view matrix of reflections
extern s16 PlayerWindowToRender;
extern GXColor WhiteColor;

extern AnimalDefinition AnimalDefinitionArray[MAX_ANIMAL_TYPES];
extern AnimalStruct Animals[];
extern WorldOBB AnimalOBBs[];
extern AnimalPrism AnimalPrisms[];
extern AnimalDefinition* AnimalDefinitions;
extern s16 AnimalTypes;
extern s16 NumAnimals;
extern Scene* ScenePointer;
extern GeomStruct* ObjectPointer;
extern FileContents AnimalsAllEntryTable[MAX_ANIMAL_TYPES];
extern u32 lbl_80691418; // the size of Animal/Animals.all

void DrawAnimal(s16 idx);
void DrawAnimalReflection(s16 idx);
void UpdateAnimalBuoyancy(AnimalStruct* animal);
void AnimalFollowBuoyPath(s32 idx, f32 arrivalRadius);
void UpdateDolphinBehavior(s32 idx);
void UpdatePenguinAnimFromState(s32 idx);
void UpdateYellowHeliAltitude(s32 idx);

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
