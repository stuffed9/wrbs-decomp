#ifndef WR_WRANIMAL_H
#define WR_WRANIMAL_H

// Functions of wrAnimal.c.

#include <dolphin.h>

typedef struct GeomStruct GeomStruct;
typedef struct FileContents FileContents;

void CountAnimalTypes(void);
void ParseAnimalsAllHeader(FileContents* file);
void PrepareAnimalsForRender(void);
void DrawAnimals(void);
void DrawAnimalPart(GeomStruct* part);
f32 Normalize_Minus180_180(f32 angle);
f32 Normalize0_360(f32 angle);

// Not decompiled yet: these signatures come from their callers.
void InitAnimals(void);
void InitAndLoadAnimals(void);
void InitAnimalsFromMemInfo(void);
void FreeAnimals(void);
void UpdateAnimals(void);

#endif // WR_WRANIMAL_H
