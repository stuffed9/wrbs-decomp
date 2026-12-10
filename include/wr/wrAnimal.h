#ifndef WR_WRANIMAL_H
#define WR_WRANIMAL_H

// Functions of wrAnimal.c.

#include <dolphin.h>
#include <wr/animal.h>
#include <wr/coursecollision.h>
#include <wr/qvstruct.h>

typedef struct GeomStruct GeomStruct;
typedef struct FileContents FileContents;

void CountAnimalTypes(void);
void ParseAnimalsAllHeader(FileContents* file);
void PrepareAnimalsForRender(void);
void DrawAnimals(void);
void DrawAnimalPart(GeomStruct* part);
f32 Normalize_Minus180_180(f32 angle);
f32 Normalize0_360(f32 angle);
void InitAnimalsFromMemInfo(void);
void UpdateAnimals(void);
void InitAnimals(void);
void InitAndLoadAnimals(void);
void FreeAnimals(void);
void DrawAnimalReflections(void);

extern AnimalStruct Animals[];
extern WorldOBB AnimalOBBs[];
extern AnimalPrism AnimalPrisms[];
extern QvStruct AnimalQvStructArray[];
extern u8 AnyAnimalOBBIsRamp;
extern AnimalDefinition* AnimalDefinitions;
extern s16 NumAnimals;
extern s16 NumAnimalPrisms;
extern s16 NumAnimalOBBs;
extern u32 AnimalsAllFileSize; // the size of Animal/Animals.all

#endif // WR_WRANIMAL_H
